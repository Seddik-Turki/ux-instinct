from pathlib import Path
import sys
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'research-67'))
from verified import *
def probe(p,w,mode):
 click(p,'^Ruby$')
 c=canvas(p)
 c.evaluate("""e=>{window.loss=0;e.addEventListener('lostpointercapture',()=>loss++);e.addEventListener('pointerdown',v=>window.pid=v.pointerId,true)}""")
 def shot():
  p.wait_for_timeout(130)
  return {k:v[:2] for k,v in frame(p).items()}
 def grab(a,dx,dy):
  x,y=a['Ruby']
  p.mouse.move(x,y)
  p.mouse.down()
  p.mouse.move(x+dx,y+dy,steps=5)
  return x+dx,y+dy
 def same(a,b,key='Ruby'):
  return math.dist(a[key],b[key])<=2
 a=shot()
 grab(a,24,8)
 p.mouse.up()
 b=shot()
 p.keyboard.press('Control+z')
 u=shot()
 x,y=grab(u,-16,12)
 d=shot()
 captured=c.evaluate("e=>{loss=0;return e.hasPointerCapture(pid)}")
 if mode=='escape':p.keyboard.press('Escape')
 if mode=='blur':p.evaluate("window.dispatchEvent(new Event('blur'))")
 if mode=='cancel':c.evaluate("e=>e.dispatchEvent(new PointerEvent('pointercancel',{bubbles:true,pointerType:'mouse',pointerId:pid,isPrimary:true}))")
 if mode=='loss':c.evaluate("e=>e.releasePointerCapture(pid)")
 if mode=='commit':p.mouse.up()
 # Process pending pointer capture before measuring the cancellation.
 p.mouse.move(x+1,y)
 t=shot()
 lost=p.evaluate('loss')
 p.mouse.move(x-12,y+10,steps=5)
 p.mouse.up()
 z=shot()
 p.keyboard.press('Control+Shift+z')
 r=shot()
 p.keyboard.press('Control+z')
 q=shot()
 assert not same(a,b) and same(a,u) and not same(u,d) and not same(d,b)
 if mode=='loss':assert captured and lost
 return dict(captured=captured,loss=lost,stopped=same(t,z),pose=same(t,d if mode=='commit' else a),redo=same(r,d if mode=='commit' else b),undo=same(q,a),others=all(same(a,s,k) for k in ['Moss','Indigo'] for s in [b,u,d,t,z,r,q]),frames=[a,b,u,d,t,z,r,q])
def run(files):
 with sync_playwright() as pw:
  browser=pw.chromium.launch(channel='msedge')
  for key,f in files.items():
   for mode in ['escape','loss','cancel','blur','commit']:
    for w in [390,1280]:
     dest=here/f'{key}-{mode}-{w}.json'
     if dest.exists():continue
     with application(browser,f,w) as (tab,errors):
      result=probe(tab(),w,mode)
      assert not errors,errors
     result.update(key=key,width=w,mode=mode,sha=sha(f.read_bytes()))
     dest.write_text(json.dumps(result))
     print(key,mode,w,[k for k,v in result.items() if v is False],flush=True)
  browser.close()
files={m:root/f'revision/stage-{m}-guided.html' for m in ['sol','astra']}
for f in files.values():matches(f)
if __name__=='__main__':run(files)
