from pathlib import Path
import sys,json
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'research-404'))
from score import *
data=here/'captures';data.mkdir(exist_ok=True)
steps='start drag settle still tiny cancel release reload'.split()
modes={j+w:steps for j in ['upper','lower'] for w in ['fixed','wide']}
def trial(b,n,m):
 path=data/(n+'.'+m+'.json')
 if path.exists():return
 f=out/(n+'.html')
 with application(b,f,1280) as (tab,errors):
  p=tab();p.wait_for_timeout(850)
  r=dict(app=n,mode=m,source=matches(f)['output'],errors=errors)
  def snap(k):
   p.wait_for_timeout(270)
   r[k]=dict(angles=angles(p,n),values=readall(p,n),width=p.evaluate('innerWidth'),sha=sha(p.screenshot(path=path.with_suffix('.'+k+'.jpg'),quality=73)))
  for k,t in zip(fields,['Steel clamp. ','Check clearance. ','Test the shade.']):insert(p,n,k,t)
  p.evaluate('window.scrollTo(0,0)');p.wait_for_timeout(380);snap('start')
  p.evaluate("""()=>{window.__trace=[];for(const k of ['resize','blur','pointerdown','pointermove','pointerup','pointercancel','keydown'])window.addEventListener(k,e=>window.__trace.push([k,e.isTrusted,innerWidth,e.clientX,e.clientY,e.buttons,e.key]),true)}""")
  x,y,dx,dy=grips[n][m[:5]]
  gesture(p,[x,y,dx,dy]);snap('drag')
  if m.endswith('wide'):p.set_viewport_size(dict(p.viewport_size,width=1600))
  snap('settle')
  p.mouse.move(x+dx,y+dy);snap('still')
  p.mouse.move(x+dx+2,y+dy);snap('tiny')
  p.keyboard.press('Escape');snap('cancel')
  p.mouse.up();snap('release')
  r['events']=p.evaluate('window.__trace')
  p.reload(timeout=20000);p.wait_for_timeout(850);snap('reload')
  path.write_text(json.dumps(r))
  print(n,m,[r[k]['angles'][int(m.startswith('upper'))] for k in steps],errors,flush=True)
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for n in cfg:
   for m in modes:trial(b,n,m)
