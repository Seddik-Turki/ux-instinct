from pathlib import Path
import sys
sys.path.insert(0,str(Path('../research-163').resolve()))
from workflow import *
def attempt(tab,name,r,delay):
 p=tab()
 p.set_default_timeout(7500)
 p.wait_for_timeout(700)
 interact(p,'home',name)
 interact(p,'toggle',name)
 t=fields(p,name)[1]
 t.click()
 p.keyboard.type('Mount at 174',delay=52)
 if delay:p.wait_for_timeout(delay)
 p.close()
 q=tab()
 q.set_default_timeout(7500)
 q.wait_for_timeout(780)
 interact(q,'home',name)
 r['restored']=draft_value(q,name)
 r['leaked']='Mount at 174' in getloc(q,'log',name).inner_text()
 r['pass']=r['restored']=='Mount at 174' and not r['leaked']
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for name in sorted(cfg):
  f=out/(name+'.html')
  matches(f)
  for delay in [0,1000]:
   dest=Path(name+'.'+str(delay)+'.json')
   if dest.exists():continue
   with application(b,f,1280) as (tab,errors):
    r=dict(errors=errors,delay=delay,digest=sha(f.read_bytes()))
    try:attempt(tab,name,r,delay)
    except Exception as e:r['issue']=repr(e)[:170]
    dest.write_text(json.dumps(r))
    print(name,delay,r.get('pass'),r.get('restored'),r.get('issue'),flush=True)
 b.close()
