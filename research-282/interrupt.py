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
 p.evaluate("""()=>{window.events=[];for(let k of ['keydown','keyup','blur','focus'])addEventListener(k,e=>{if(e.key==='ArrowRight'||e.target===window)events.push([k,e.isTrusted,e.repeat,e.target.tagName])},true)}""")
 for i in range(4):
  p.keyboard.down('ArrowRight')
  r['move'+str(i)]=coords(p,name)
 p.evaluate("""()=>{window.restoreFocus=document.activeElement;const f=document.createElement('iframe');f.id='focus-break';f.style='position:fixed;width:2px;height:2px;left:0;top:0';document.body.append(f);f.contentWindow.focus()}""")
 p.keyboard.up('ArrowRight')
 p.wait_for_timeout(440)
 r['away']=coords(p,name)
 p.evaluate("""()=>{restoreFocus.focus({preventScroll:true});document.querySelector('#focus-break').remove()}""")
 r['return']=coords(p,name)
 r['tap']=press(p,name,'ArrowRight')
 for k in ['undoTap','undoHold']:r[k]=press(p,name,'Control+z')
 for k in ['redoHold','redoTap']:r[k]=press(p,name,'Control+Shift+z')
 r['events']=p.evaluate('window.events')
 r['setup']=[x[0] for x in r['events'] if x[1]]==['keydown']*4+['blur','focus','keydown','keyup']
 poses=[r['start']]+[r['move'+str(i)] for i in range(4)]+[r['tap']]
 r['movement']=all(change(x,y,1) for x,y in zip(poses,poses[1:]))
 r['stable']=r['move3']==r['away']==r['return']
 r['ok']=r['setup'] and r['stable'] and r['movement'] and r['undoTap']==r['move3']==r['redoHold'] and r['undoHold']==r['start'] and r['redoTap']==r['tap']
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in sorted(out.glob('*.html')):
  if n==275 and 'control' in f.name:continue
  if not f.with_suffix('.fixed').exists():continue
  dest=folder/(f.stem+'.json')
  if dest.exists():continue
  with application(b,f,1280) as (tab,errors):
   r=dict(source=matches(f)['output'],errors=errors)
   trial(tab(),f.stem,r)
   assert not errors
   if not r['setup']:print(r['events']);break
   dest.write_text(json.dumps(r))
   print(n,f.stem,r['movement'],r['ok'],flush=True)
 b.close()
