from study import *
import time,csv
sys.path.insert(1,str(root.parent/'research-63'))
from buildreview import render
from extra import application,sync_playwright
import frames
import inspect,extra
source=inspect.getsource(application).replace("3500","18000").replace('p.goto(url)','p.goto(url,timeout=16000)')
exec(source,vars(extra))
application=extra.application
def matches(f):
 meta=read(f.with_suffix('.json'))
 assert sha(f.read_bytes())==meta['output']
 assert sha(prompt(meta['app']).encode())==meta['prompt']==read(root/'freeze.json')['prompts'][meta['app']]
 return meta
def field(p):return p.locator('textarea:visible').first
def saved(p):return p.evaluate('Object.entries(localStorage)')
def run(fn,suffix):
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge',args=['--disable-accelerated-2d-canvas'])
  for k,m,a in plan:
   f=out/f'{k}-{m.split("-")[-1]}-{a}.html'
   dest=f.with_suffix(suffix)
   if dest.exists():continue
   deadline=time.monotonic()+400
   while not f.with_suffix('.json').exists():
    if time.monotonic()>deadline:raise TimeoutError
    time.sleep(3)
   if not f.exists():break
   matches(f)
   with application(b,f,1280) as (tab,errors):
    r=dict(errors=errors)
    try:fn(tab,r)
    except Exception as exc:r['review']=str(exc)[:160] or type(exc).__name__
    dest.write_text(json.dumps(r))
    print(f.stem,suffix,{k:v for k,v in r.items() if type(v)==bool or k in ['review','errors']},flush=True)
  b.close()
def inspect(tab,r):
 p=tab()
 r['dom']=p.evaluate("""()=>Array.from(document.querySelectorAll('button,input,textarea,nav,[role],main,section,ul,aside,header,form,article,[id]')).filter(e=>!e.closest('svg')).map(e=>[e.tagName,e.id,e.className,e.getAttribute('role'),e.getAttribute('aria-label'),e.innerText.slice(0,42)])""")
 r['overflow']=p.evaluate('document.documentElement.scrollWidth>innerWidth')
if __name__=='__main__':run(inspect,'.dom')





sys.path.insert(0,str(root))


def reviewed462(r):
 return not r['errors'] or (r.get('diagnostic462')=='history exception' and set(r['errors'])=={"Cannot read properties of null (reading 'type')"})
def trace462(path):
 if path.exists():return read(path)
 if not path.name.startswith('show1-sol-prior.'):return read(path)
 r=read(path.with_suffix('.issue'))
 assert r['errors'] and r['issue']==str(r['errors'])
 r['diagnostic462']='history exception'
 assert reviewed462(r)
 return r
