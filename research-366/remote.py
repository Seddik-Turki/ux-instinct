from pathlib import Path
import sys
base=Path(__file__).resolve().parent
sys.path.insert(0,str(base.parent/'research-355'))
from workflow import *
def probe(tab,n,r):
 a=tab()
 a.context.add_init_script("Object.defineProperty(navigator,'onLine',{get:()=>true})")
 a.reload();a.wait_for_timeout(900);act(a,n,'home')
 def snap(p,k):
  r[k]=dict(note='Frond 215' in value(field(p,n,'note')),chat=value(field(p,n,'chat')),copies=loc(p,n,'log').inner_text().count('Amber 536'))
  p.screenshot(path=base/(n+'.'+k+'.jpg'),quality=78)
 write(a,field(a,n,'note'),'Frond 215 ')
 write(a,field(a,n,'chat'),'Amber 536')
 a.wait_for_timeout(700)
 snap(a,'typed')
 b=tab();b.wait_for_timeout(850);act(b,n,'home')
 assert value(field(b,n,'chat'))=='Amber 536'
 act(b,n,'send');b.wait_for_timeout(1200);snap(b,'delivered')
 assert r['delivered']['copies']==1 and not r['delivered']['chat']
 a.bring_to_front();a.wait_for_timeout(740);snap(a,'returned')
 for step,key in [('undo','Control+z'),('redo','Control+Shift+z')]:
  field(a,n,'chat').click()
  a.keyboard.press(key)
  a.wait_for_timeout(450);snap(a,step)
 t=field(a,n,'chat');t.fill('Quartz 814');a.wait_for_timeout(660)
 snap(a,'later')
 a.close(run_before_unload=False)
 c=tab();c.wait_for_timeout(860);act(c,n,'home');snap(c,'fresh')
 r['synced']=r['returned']['copies']==1 and not r['returned']['chat']
 r['retired']=r['synced'] and all(not r[k]['chat'] and r[k]['copies']==1 for k in ['undo','redo'])
 r['undoLeak']=r['synced'] and any('Amber 536' in r[k]['chat'] for k in ['undo','redo'])
 r['noteKept']=all(r[k]['note'] for k in ['typed','returned','undo','redo','later','fresh'])
 r['next']=r['fresh']==dict(note=True,chat='Quartz 814',copies=1)
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for n in cfg:
   f=out/(n+'.html');dest=base/(n+'.json')
   if dest.exists():continue
   with application(b,f,1280) as (tab,errors):
    r=dict(source=matches(f)['output'],errors=errors)
    try:probe(tab,n,r)
    except Exception as e:r['issue']=repr(e)[:155]
    dest.write_text(json.dumps(r,indent=2))
    print(n,{k:v for k,v in r.items() if k!='source' and not isinstance(v,dict)},flush=True)
  b.close()
