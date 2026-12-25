from pathlib import Path
import sys
sys.path.insert(0,str(Path('../research-98').resolve()))
from probe import *
def trial(tab,f,r):
 p=setup(tab)
 x,y=points(f)
 a=r['initial']=coordinates(p)
 p.evaluate("""()=>{window.events109=[];for(let k of ['pointerdown','pointerup','gotpointercapture','lostpointercapture','pointercancel'])addEventListener(k,e=>events109.push([k,e.pointerId,e.isTrusted,e.target.tagName]),true)}""")
 move(p,x,y,-48,17)
 r['preview']=coordinates(p)
 r['release']=p.evaluate("""()=>{let id=events109[0][1],el=Array.from(document.querySelectorAll('*')).find(e=>e.hasPointerCapture(id)); if(!el)return false;el.releasePointerCapture(id);return true}""")
 p.mouse.move(x-61,y+30,steps=3)
 r['afterLoss']=coordinates(p)
 p.mouse.up()
 r['released']=coordinates(p)
 events=r['events']=p.evaluate('events109')
 seq=[k for k,i,trusted,el in events if trusted and i==events[0][1]]
 r['valid']=isolated(a,r['preview']) and r['release'] and all(z in seq for z in ['gotpointercapture','lostpointercapture','pointerup']) and seq.index('gotpointercapture')<seq.index('lostpointercapture')<seq.index('pointerup')
 r['rollback']=r['valid'] and r['released']==a==r['afterLoss']
 if not r['rollback']:return
 move(p,x,y,48,21)
 p.mouse.up()
 z=r['fresh']=coordinates(p)
 r['nextDrag']=isolated(a,z)
 r['undo']=r['nextDrag'] and key(p,'Control+z')==a
 if not r['undo']:return
 move(p,x,y,-48,17)
 r['secondPreview']=coordinates(p)
 p.evaluate("""()=>{let id=events109[0][1];document.querySelector('canvas').releasePointerCapture(id)}""")
 p.mouse.move(x-62,y+25)
 p.mouse.up()
 r['secondEnd']=coordinates(p)
 r['allEvents']=p.evaluate('events109')
 recent=[k for k,i,trusted,el in r['allEvents'] if trusted][-4:]
 r['secondLost']=recent==['pointerdown','gotpointercapture','lostpointercapture','pointerup']
 r['redo']=r['secondLost'] and isolated(a,r['secondPreview']) and r['secondEnd']==a and key(p,'Control+Shift+z')==z
with sync_playwright() as pw:
 browser=pw.chromium.launch(channel='msedge')
 for f in sorted(out.glob('stage*-'+sys.argv[1]+'.html')):
  matches(f)
  dest=Path('outputs',f.stem+'.capture')
  if dest.exists():continue
  with application(browser,f,1280) as (tab,errors):
   r=dict(errors=errors)
   try:trial(tab,f,r)
   except Exception as exc:r['issue']=repr(exc)[:160]
   dest.write_text(json.dumps(r))
   print(f.stem,{k:v for k,v in r.items() if type(v)==bool or k in ['errors','issue']},flush=True)
 browser.close()
