from gallery import *
from playwright.sync_api import sync_playwright
from contextlib import contextmanager
@contextmanager
def load(browser,f,w=1280,store=None,touch=False):
 ctx=browser.new_context(offline=True,has_touch=touch,viewport=dict(width=w,height=860))
 try:
  p=ctx.new_page()
  p.set_default_timeout(2400)
  errors=[]
  p.on('pageerror',lambda e:errors.append(str(e)[:100]))
  p.goto((root/'harness.html').as_uri())
  p.set_content('<iframe style="position:fixed;inset:0;width:100%;height:100%;border:none" allow="fullscreen" sandbox="allow-scripts allow-forms"></iframe>')
  meta=json.loads(f.with_suffix('.json').read_text())
  assert hashlib.sha256(f.read_bytes()).hexdigest()==meta['output']
  src=wrap(f.read_text(encoding='utf8'))
  if store is not None:src=src.replace('const m=new Map();','const m=new Map('+json.dumps(store).replace('<',r'\u003c')+');',1)
  p.locator('iframe').evaluate('(e,src)=>{e.srcdoc=src}',src)
  p.wait_for_timeout(450)
  fr=p.frames[-1]
  yield p,fr,errors
 finally:ctx.close()
def stored(fr):
 return fr.evaluate("()=>Array.from({length:localStorage.length},(_,i)=>[localStorage.key(i),localStorage.getItem(localStorage.key(i))])")
def run(name,actions,widths=(390,1280),filter_names=()):
 with sync_playwright() as pw:
  browser=pw.chromium.launch(channel='msedge',args=['--disable-lcd-text','--disable-gpu'])
  results={}
  for f in sorted(out.glob(name+'-*.html')):
   if filter_names and not any(x in f.name for x in filter_names):continue
   for w in widths:
    report=results[f.stem+str(w)]={}
    try:
     with load(browser,f,w) as (p,fr,errors):
      report['errors']=errors
      report['overflow']=fr.evaluate('document.documentElement.scrollWidth>innerWidth')
      report['buttons']=fr.locator('button:visible').count()
      p.screenshot(path=out/(f.stem+str(w)+'.png'))
     for k,test in actions.items():
      try:
       with load(browser,f,w,touch=True) as (p,fr,errors):
        result=test(p,fr)
        report[k]=result
        report['errors'].extend(errors)
      except Exception as e:report[k]={'inconclusive':str(e)[:280]}
    except Exception as e:report['inconclusive']=str(e)[:220]
    print(f.stem,w,str(report)[:470],flush=True)
  browser.close()
  dest=root/(name+('-partial' if filter_names else '')+'-results.json')
  dest.write_text(json.dumps(results,indent=2),encoding='utf8')
if __name__=='__main__':
 import sys
 run(sys.argv[1],{})
