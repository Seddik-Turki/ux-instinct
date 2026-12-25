from pathlib import Path
import sys
lab=Path.cwd()
sys.path.insert(0,str(lab.parent/'research-284'))
from test import *
def trial(p,name,r):
 p.wait_for_timeout(880)
 p.set_default_timeout(4400)
 p.mouse.click(*locate(p)[:2])
 p.evaluate("""()=>{window.holds=[];addEventListener('keydown',e=>{if(e.key==='ArrowRight')holds.push([e.isTrusted,e.repeat])},true)}""")
 r['start']=coords(p,name)
 p.keyboard.down('ArrowRight')
 r['one']=coords(p,name)
 p.keyboard.down('ArrowRight')
 r['two']=coords(p,name)
 camera=control(p,name,'Back')
 camera.focus()
 r['cameraFocus']=focus(camera)
 p.keyboard.down('ArrowRight')
 r['camera']=coords(p,name)
 p.mouse.click(*locate(p)[:2])
 r['again']=coords(p,name)
 p.keyboard.down('ArrowRight')
 r['repeat']=coords(p,name)
 p.keyboard.up('ArrowRight')
 r['tap']=press(p,name,'ArrowRight')
 r['undoTap']=press(p,name,'Control+z')
 r['undoHold']=press(p,name,'Control+z')
 r['events']=p.evaluate('window.holds')
 r['setup']=r['events']==[[True,x] for x in [False,True,True,True,False]] and r['cameraFocus'] and change(r['start'],r['one'],1) and change(r['one'],r['two'],1)
 r['cameraSafe']=r['camera']==r['two']
 r['repeatSafe']=r['repeat']==r['again']==r['camera']
 r['resume']=change(r['repeat'],r['tap'],1)
 r['undo']=r['undoTap']==r['two'] and r['undoHold']==r['start']
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in sorted(out.glob('*.html')):
  dest=lab/(f.stem+'.json')
  if dest.exists():continue
  with application(b,f,1280) as (tab,errors):
   r=dict(errors=errors,source=matches(f)['output'])
   try:trial(tab(),f.stem,r)
   except Exception as e:r['issue']=repr(e)[:180]
   dest.write_text(json.dumps(r))
   print(f.stem,*[r.get(k) for k in ['setup','cameraSafe','repeatSafe','resume','undo','issue']],flush=True)
 b.close()
