from pathlib import Path
import sys,json
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'research-404'))
from score import *
data=here/'captures';data.mkdir(exist_ok=True)
modes={'single':['start','drag','cancel','reload'],'double':['start','drag','second','move','cancel','reload']}
def trial(b,n,m):
 path=data/(n+'.'+m+'.json')
 if path.exists():return
 f=out/(n+'.html')
 with application(b,f,1280) as (tab,errors):
  p=tab();p.wait_for_timeout(800)
  r=dict(app=n,mode=m,source=matches(f)['output'],errors=errors)
  def snap(k):
   p.wait_for_timeout(280)
   r[k]=dict(angles=angles(p,n),values=readall(p,n),events=p.evaluate('window.__log'),sha=sha(p.screenshot(path=path.with_suffix('.'+k+'.jpg'),quality=75)))
  for k,t in zip(fields,['Steel clamp. ','Check clearance. ','Test the shade.']):insert(p,n,k,t)
  p.evaluate('window.scrollTo(0,0)');p.wait_for_timeout(320)
  p.evaluate("""()=>{window.__log=[];for(let k of ['pointerdown','pointermove','pointerup','pointercancel','lostpointercapture'])window.addEventListener(k,e=>window.__log.push([k,e.isTrusted,e.pointerId,e.pointerType,e.clientX,e.clientY,e.isPrimary]),true)}""")
  c=p.context.new_cdp_session(p)
  def touch(kind,*points):
   c.send('Input.dispatchTouchEvent',dict(type='touch'+kind,touchPoints=list(points)))
  def point(j,frac):
   x,y,dx,dy=grips[n][['upper','lower'][j]]
   return dict(x=round(x+dx*frac),y=round(y+dy*frac),id=j+1,radiusX=2,radiusY=2,force=0.6)
  snap('start')
  touch('Start',point(0,0))
  for i in range(1,11):touch('Move',point(0,i/10))
  snap('drag')
  if m=='double':
   touch('Start',point(0,1),point(1,0));snap('second')
   for i in range(1,11):touch('Move',point(0,1),point(1,i/10))
   snap('move')
  touch('Cancel');snap('cancel')
  p.reload(timeout=17000);p.wait_for_timeout(820);p.evaluate("window.__log=[]");snap('reload')
  path.write_text(json.dumps(r))
  print(n,m,[r[k]['angles'] for k in modes[m]],[(e[0],e[2]) for e in r['cancel']['events'] if e[0]!='pointermove'],errors,flush=True)
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for n in sys.argv[1:] or cfg:
   for m in modes:trial(b,n,m)
