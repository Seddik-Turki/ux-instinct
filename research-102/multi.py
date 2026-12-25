from pathlib import Path
import sys
sys.path.insert(0,str(Path('../research-98').resolve()))
from probe import *
def two(tab,f,r):
 p=setup(tab)
 x,y=points(f)
 u,v=read(f.with_suffix('.1280'))['points'][1][:2]
 p.evaluate("""()=>{window.trace=[];for(let k of ['pointerdown','pointermove','pointercancel','pointerup','lostpointercapture'])addEventListener(k,e=>trace.push([k,e.pointerId,e.clientX,e.clientY,e.target.tagName]),true)}""")
 client=p.context.new_cdp_session(p)
 def touch(k,*pts):
  client.send('Input.dispatchTouchEvent',dict(type='touch'+k,touchPoints=[dict(x=a,y=b,id=i+1) for i,(a,b) in enumerate(pts)]))
 a=r['start']=coordinates(p)
 touch('Start',(x,y))
 for i in range(1,7):touch('Move',(x+i*7,y+i*3))
 b=r['first']=coordinates(p)
 touch('Start',(x+42,y+18),(u,v))
 for i in range(1,7):touch('Move',(x+42,y+18),(u+i*8,v+i*3))
 c=r['second']=coordinates(p)
 for i in range(1,7):touch('Move',(x+42+i*6,y+18),(u+48,v+18))
 d=r['continued']=coordinates(p)
 touch('End')
 e=r['released']=coordinates(p)
 r['trace']=p.evaluate('trace')
 r['valid']=sum(k[0]=='pointerdown' and k[-1]=='CANVAS' for k in r['trace'])==2 and isolated(a,b)
 r['stable']=b==c
 r['owner']=isolated(c,d) and isolated(a,d) and d==e
 r['undo']=key(p,'Control+z')==a and e!=a
 r['redo']=r['undo'] and key(p,'Control+Shift+z')==e
with sync_playwright() as pw:
 browser=pw.chromium.launch(channel='msedge')
 for f in out.glob('stage*-'+sys.argv[1]+'.html'):
  matches(f)
  dest=Path('outputs',f.stem+'.multi')
  if dest.exists():continue
  with application(browser,f,1280) as (tab,errors):
   r=dict(errors=errors)
   try:two(tab,f,r)
   except Exception as exc:r['issue']=repr(exc)[:180]
   print(f.stem,{k:v for k,v in r.items() if type(v)==bool or k in ['issue','errors']},flush=True)
   dest.write_text(json.dumps(r))
 browser.close()
