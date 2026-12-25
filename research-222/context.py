from pathlib import Path
import sys
lab=Path.cwd()
sys.path.insert(0,str(lab.parent/'research-218'))
from views import *
name='show2-sol-nudge'
src=out/(name+'.html')
raw=get(src)
fixed=lab/'context.html'
s=raw
for a,b in [
 ('let selected = exhibits[0];','let selected = exhibits[0], moveSelected = false;'),
 ('function select(exhibit) {','function select(exhibit) {\n  moveSelected = true;'),
 ('  if (exhibit) select(exhibit);','  if (exhibit) select(exhibit); else moveSelected=false;'),
 ('canvas.addEventListener("keydown", event => {','canvas.addEventListener("blur", finishKeys);\ncanvas.addEventListener("keydown", event => {\n  if (moveSelected) return nudge(event, selected);'),
 ('<strong>Drag an exhibit</strong> to move it','<strong>Select an exhibit</strong> to drag or nudge with arrows'),
 ('<strong>Drag empty space</strong> or use arrows here to orbit','<strong>Select empty space</strong> to orbit with arrows or drag')]:
 assert s.count(a)==1,a
 s=s.replace(a,b)
fixed.write_bytes(s.encode())
fixed.with_suffix('.json').write_text(json.dumps(dict(source=matches(src)['output'],output=sha(fixed.read_bytes()))))
def run(tab,r):
 p=tab()
 p.set_default_timeout(12000)
 p.wait_for_timeout(920)
 c=p.locator('canvas:visible').first
 pick(p,name,'capsule')
 a=r['start']=coords(p,name)
 pt=locate(p)
 p.mouse.click(*pt[:2])
 p.wait_for_timeout(230)
 def image():
  p.mouse.move(0,0)
  p.wait_for_timeout(170)
  return sha(c.screenshot())
 x=image()
 r['right']=h=press(p,name,'ArrowRight')
 r['changed']=image()!=x
 r['nudge']=change(a,h,1)
 r['undo']=press(p,name,'Control+z')==a
 r['redo']=press(p,name,'Control+Shift+z')==h
 bounds=c.bounding_box()
 p.mouse.click(bounds['x']+bounds['width']*.27,bounds['y']+bounds['height']*.28)
 p.wait_for_timeout(250)
 y=image()
 r['floor']=press(p,name,'ArrowRight')==h and image()!=y
 r['historyAfterCamera']=press(p,name,'Control+z')==a
 pick(p,name,'rover')
 q=coords(p,name)
 r['inventory']=change(q,press(p,name,'ArrowRight'),0)
 r['pass']=all(r[k] for k in ['nudge','undo','redo','floor','historyAfterCamera','inventory'])
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for rep in [0,1]:
  for f in ([src,fixed] if not rep else [fixed,src]):
   target=lab/f'{rep}-{f.stem}.json'
   if target.exists():continue
   with application(b,f,1280) as (tab,errors):
    r=dict(source=sha(f.read_bytes()),errors=errors)
    run(tab,r)
    target.write_text(json.dumps(r))
    print(f.name,r['nudge'],r['floor'],r['inventory'],r['pass'],flush=True)
 b.close()
