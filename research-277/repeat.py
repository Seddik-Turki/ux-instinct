from pathlib import Path
import sys
lab=Path.cwd()
n=int(sys.argv[1])
src=lab.parent/f'research-{n}'
sys.path.insert(0,str(src))
from test import *
folder=lab/str(n)
folder.mkdir(exist_ok=True)
def trial(p,name,r):
 p.wait_for_timeout(860)
 p.mouse.click(*locate(p)[:2])
 r['start']=coords(p,name)
 p.evaluate("""()=>{window.events=[];addEventListener('keydown',e=>{if(e.key==='ArrowRight')events.push([e.isTrusted,e.repeat,e.target.tagName])},true)}""")
 for i in range(4):
  p.keyboard.down('ArrowRight')
  r['move'+str(i)]=coords(p,name)
 p.keyboard.up('ArrowRight')
 r['tap']=press(p,name,'ArrowRight')
 for k in ['undoTap','undoHold']:r[k]=press(p,name,'Control+z')
 for k in ['redoHold','redoTap']:r[k]=press(p,name,'Control+Shift+z')
 r['events']=p.evaluate('window.events')
 assert [x[:2] for x in r['events']]==[[True,i in [1,2,3]] for i in range(5)]
 poses=[r['start']]+[r['move'+str(i)] for i in range(4)]+[r['tap']]
 r['movement']=all(change(x,y,1) for x,y in zip(poses,poses[1:]))
 r['ok']=r['movement'] and r['undoTap']==r['move3']==r['redoHold'] and r['undoHold']==r['start'] and r['redoTap']==r['tap']
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in sorted(out.glob('*.html')):
  if n==275 and 'control' in f.name:continue
  if not f.with_suffix('.fixed').exists():continue
  dest=folder/(f.stem+'.hold')
  if dest.exists():continue
  with application(b,f,1280) as (tab,errors):
   r=dict(source=matches(f)['output'],errors=errors)
   trial(tab(),f.stem,r)
   assert not errors
   dest.write_text(json.dumps(r))
   print(n,f.stem,r['movement'],r['ok'],flush=True)
 b.close()
