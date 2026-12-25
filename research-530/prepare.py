"""Use only completed and verified pilot outputs. Never manufacture missing sides."""
from ballot import *
from jobs import read,sha,sizes,render
from playwright.sync_api import sync_playwright
import base64,html
study=root
sys.path.insert(0,str(study))
from run import validated,message
def pairs():
 groups={}
 for job in validated():
  stem=study/'outputs'/job['id']
  if not stem.with_suffix('.json').exists():continue
  rec=read(stem.with_suffix('.json'))
  assert rec['job']==job and rec['hint']==message(job)[1]
  if not rec['valid']:continue
  file=stem.with_suffix('.html')
  assert rec['output']==sha(file.read_bytes())
  groups.setdefault((job['app'],job['model'],job['repeat']),{})[job['arm']]=file
 return groups
def capture(b,app,path,w,h):
 p=b.new_page(viewport=dict(width=w,height=h),offline=True)
 try:
  errors=[];p.on('pageerror',lambda e:errors.append(str(e)[:150]))
  markup='<meta charset=utf-8><style>body{margin:0}iframe{border:none;width:100vw;height:100vh}</style><iframe sandbox="allow-scripts allow-forms" srcdoc="'+html.escape(app.replace('__SAVED__','[]'),quote=True)+'"></iframe>'
  url='http://127.0.0.1:48731/offline'
  p.route('**/*',lambda r:r.fulfill(body=markup,content_type='text/html; charset=utf-8') if r.request.url==url else r.abort())
  p.goto(url,wait_until='domcontentloaded')
  f=p.locator('iframe').first.element_handle().content_frame()
  f.wait_for_function('document.body && document.body.innerText.trim().length>20',timeout=180000)
  f.evaluate('async()=>{await document.fonts.ready;await Promise.allSettled([...document.images].filter(x=>x.loading!=="lazy").map(x=>x.decode()))}')
  p.wait_for_timeout(900)
  audit=f.evaluate((study/'release/ux-instinct/scripts/visual-probe.js').read_text())
  stats=f.evaluate('[innerWidth,innerHeight,document.documentElement.scrollWidth-innerWidth]')
  assert stats[:2]==[w,h]
  image=p.screenshot(quality=87,path=path)
  meta=dict(image=sha(image),app=sha(app.encode()),stats=stats,flags=audit,errors=errors)
  from metrics import measure
  meta['contrast']=measure(p,f)
  path.with_suffix('.json').write_text(json.dumps(meta))
  return meta
 finally:p.close()
def assemble_pairs(b,groups,dest):
 records=[]
 for k,(app,model,repeat) in enumerate(sorted(groups,key=lambda k:(k[2],k[1],k[0]))):
  pair=groups[app,model,repeat]
  assert set(pair)=={'control','skill'}
  title={'screen':'Pleat','wardrobe':'Selvedge'}[app]
  r=dict(label=title+' · '+str(k+1),id='check530-'+str(k+1),model=model,scenario=app,apps=[],samples=[{},{}],tests=[{},{}])
  for j,arm in enumerate(['control','skill']):
   f=pair[arm];a=render(f);r['apps'].append(a)
   for ix,(w,h) in enumerate(sizes,1):
    path=dest/f'{f.stem}-{w}.jpg'
    meta=read(path.with_suffix('.json')) if path.with_suffix('.json').exists() else capture(b,a,path,w,h)
    assert sha(a.encode())==meta['app'] and sha(path.read_bytes())==meta['image']
    if meta['errors']:raise ValueError('Inspect capture '+path.name)
    r['samples'][j]['view.'+str(ix)]=base64.b64encode(path.read_bytes()).decode()
    r['tests'][j]['view.'+str(ix)]=f'{w} × {h}'
  records.append(r)
 return page(records)
if __name__=='__main__':
 groups=pairs()
 print(len(groups),'of 8 pairs started')
 if len(groups)!=8 or any(len(g)!=2 for g in groups.values()):sys.exit('No gallery published. Awaiting complete pairs.')
 dest=root/'frames';dest.mkdir(exist_ok=True)
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  s=assemble_pairs(b,groups,dest)
  b.close()
 with (root/'Review.html').open('x',encoding='utf8') as out:out.write(s)
