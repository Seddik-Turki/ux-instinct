from pathlib import Path
import sys,json,html
sys.path.insert(0,str(Path('../research-518').resolve()))
from jobs import *
from playwright.sync_api import sync_playwright
dest=Path('phone');dest.mkdir(exist_ok=True)
box=(folder(504)/'visible.js').read_text()
check=Path('measure.js').read_text()
spacing="* {line-height:1.5!important;letter-spacing:.12em!important;word-spacing:.16em!important} p {margin-bottom:2em!important}"
enlarge="""()=>{const a=Array.from(document.body.querySelectorAll('*')).filter(e=>!e.closest('svg,script,style,canvas,template'));const sz=a.map(e=>parseFloat(getComputedStyle(e).fontSize));a.forEach((e,i)=>e.style.setProperty('font-size',sz[i]*1.25+'px','important'))}"""
def test(b,n,f,r):
 name=str(n)+'-'+f.stem
 path=dest/(name+'.json')
 if path.exists():return
 a=render(f);assert sha(a.encode())==read(here/'frames'/(name+'-390.json'))['app']
 p=b.new_page(viewport=dict(width=390,height=844),offline=True)
 p.set_default_timeout(120000)
 errors=[];p.on('pageerror',lambda e:errors.append(str(e)[:100]))
 url='http://127.0.0.1:48731/offline'
 markup='<meta charset=utf-8><style>body{margin:0}iframe{border:none;width:100vw;height:100vh}</style><iframe sandbox="allow-scripts allow-forms" srcdoc="'+html.escape(a.replace('__SAVED__','[]'),quote=True)+'"></iframe>'
 p.route('**/*',lambda t:t.fulfill(body=markup,content_type='text/html; charset=utf-8') if t.request.url==url else t.abort())
 p.goto(url,wait_until='domcontentloaded')
 fr=p.locator('iframe').first.element_handle().content_frame()
 fr.wait_for_function("document.body&&document.body.innerText.trim().length>25")
 fr.evaluate('async()=>await document.fonts.ready')
 p.wait_for_timeout(500)
 result={'source':r['output'],'errors':errors}
 for mode in ['default','space','size']:
  if mode=='space':css=fr.add_style_tag(content=spacing)
  if mode=='size':
   css.evaluate('s=>s.remove()');p.wait_for_timeout(300);fr.evaluate(enlarge)
  p.wait_for_timeout(360)
  g=fr.evaluate(box);d=fr.evaluate(check)
  d.update(overflow=g['overflow'],overlap=g['total'],image=sha(p.screenshot(path=dest/(name+'-'+mode+'.jpg'),quality=90)))
  result[mode]=d
 path.write_text(json.dumps(result))
 print(name,[(result[m]['overflow'],result[m]['overlap'],len(result[m]['cut']),len(result[m]['clips'])) for m in ['default','space','size']],len(errors),flush=True)
 p.close()
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for n,_,_,_,f,r in jobs():test(b,n,f,r)
  b.close()
