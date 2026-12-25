"""Two live copies of one story. Send in one, finish an unrelated edit in the other."""
import sys
from pathlib import Path
base=Path(__file__).resolve().parent
sys.path.insert(0,str(base.parent/'research-355'))
from workflow import *
def check(tab,n,r):
 token='Ceramic 248'
 def openstory():
  p=tab()
  p.wait_for_timeout(850);act(p,n,'home')
  return p
 def snap(p,key):
  data=dict(prose='Leaf 582' in value(field(p,n,'note')),text=value(field(p,n,'chat')),copies=loc(p,n,'log').inner_text().count(token))
  r[key]=data
  p.screenshot(path=base/(n+'.'+key+'.jpg'),quality=80)
  return data
 a=tab()
 a.context.add_init_script("Object.defineProperty(navigator,'onLine',{get:()=>true})")
 a.reload();a.wait_for_timeout(900);act(a,n,'home')
 write(a,field(a,n,'chat'),token);a.wait_for_timeout(950)
 b=openstory()
 assert snap(b,'shared')['text']==token,'second tab did not start with the same draft'
 a.bring_to_front();a.wait_for_timeout(450)
 act(a,n,'send');a.wait_for_timeout(1450)
 sent=snap(a,'sent')
 assert sent['copies']==1 and not sent['text'],'initial send failed'
 b.bring_to_front();b.wait_for_timeout(1000)
 observed=snap(b,'returned')
 write(b,field(b,n,'note'),'Leaf 582 ');save(b,n)
 b.wait_for_timeout(750)
 edited=snap(b,'edited')
 b.close(run_before_unload=False)
 a.wait_for_timeout(480)
 c=openstory()
 final=snap(c,'fresh')
 r['cleared']=not observed['text']
 r['updated']=observed['copies']==1
 r['preserved']=final['copies']==1 and not final['text'] and final['prose']
 r['stale']=final['text']==token
 r['lost']=final['copies']==0
with sync_playwright() as pw:
 browser=pw.chromium.launch(channel='msedge')
 for n in cfg:
  f=out/(n+'.html')
  dest=base/(n+'.json')
  if dest.exists():continue
  with application(browser,f,1280) as (tab,errors):
   r=dict(source=matches(f)['output'],errors=errors)
   try:check(tab,n,r)
   except Exception as e:r['issue']=str(e)[:175]
   dest.write_text(json.dumps(r,indent=2))
   print(n,{k:v for k,v in r.items() if k!='source' and not isinstance(v,dict)},flush=True)
 browser.close()
