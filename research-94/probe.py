from pathlib import Path
import sys
here=Path.cwd()
sys.path.insert(0,str(here.parent/'research-88'))
from check import *
def probe(tab,f,points,mode,d):
 p=tab()
 p.wait_for_timeout(510)
 x,y=points[:2]
 def readout():
  v=vals(p,f)
  assert len(v)==3,v
  return v
 def drag(dy):
  p.mouse.move(x,y)
  p.mouse.down()
  p.mouse.move(x,y+dy,steps=8)
 a=d['initial']=readout()
 drag(-29)
 p.mouse.up()
 b=d['committed']=readout()
 assert a!=b
 p.keyboard.press('Control+z')
 d['canUndo']=readout()==a
 if not d['canUndo']:
  p.close()
  p=tab()
  p.wait_for_timeout(510)
  assert readout()==a
 p.evaluate("""()=>{window.record94=[];for(let k of ['gotpointercapture','lostpointercapture','blur','pointerup']) window.addEventListener(k,e=>{if(k==='blur'&&e.target!==window)return;record94.push([k,e.isTrusted]);if(k==='gotpointercapture')window.drop94=()=>e.target.releasePointerCapture(e.pointerId)},true)}""")
 drag(32)
 d['preview']=readout()
 assert d['preview'][1]!=a[1]
 if mode=='capture':
  d['captured']=p.evaluate('()=>{if(!window.drop94)return false;drop94();return true}')
 else:p.evaluate("window.dispatchEvent(new Event('blur'))")
 p.mouse.move(x,y+38)
 d['interrupted']=readout()
 p.mouse.move(x,y+52)
 p.mouse.up()
 d['released']=readout()
 d['events']=p.evaluate('record94')
 d['observed']=mode=='blur' or ['lostpointercapture',True] in d['events'][:-1]
 d['restore']=d['released']==d['interrupted']==a if d['observed'] else None
 if d['canUndo']:
  p.keyboard.press('Control+Shift+z')
  d['redoValue']=readout()
  d['redo']=d['redoValue']==b
  if d['redo']:p.keyboard.press('Control+z')
 if readout()==a:
  drag(-29)
  p.mouse.up()
  d['retry']=readout()==b
 p.close()
if __name__=='__main__':
 with sync_playwright() as pw:
  browser=pw.chromium.launch(channel='msedge')
  for n in [88,87]:
   base=here.parent/f'research-{n}'
   for name,pts in read(base/'points.json').items():
    f=base/'outputs'/(name+'.html')
    matches(f)
    for mode in ['capture','blur']:
     dest=here/'outputs'/f'{name}.{mode}'
     if dest.exists():continue
     with application(browser,f,1280) as (tab,errors):
      d=dict(errors=errors)
      try:probe(tab,f,pts,mode,d)
      except Exception as e:d['issue']=repr(e)[:100]
      dest.write_text(json.dumps(d))
      print(name,mode,*[d.get(k) for k in ('observed','restore','redo','retry','issue')],flush=True)
  browser.close()
