from fine import *
import math
def test(b,n,side):
 path=dest/(n+'.projected'+side+'.json')
 if path.exists():return
 paths=[dest/(n+'.fine'+a+side+'.json') for a in ('','up')]
 if not all(p.exists() for p in paths):return
 x0,y0=map(read,paths);i=int(side=='right')
 def change(z):return z['forward']['angles'][i]-z['reverse']['angles'][i]
 vx,vy=change(x0),-change(y0)
 size=math.hypot(vx,vy)
 if not size:return
 dx,dy=vx/size,vy/size
 f=out/(n+'.html')
 with application(b,f,1280) as (tab,errors):
  p=tab();p.wait_for_timeout(750)
  for k,t in zip(fields,['Pearl foil. ','Fold twice. ','Proof 96.']):insert(p,n,k,t)
  ready(p);x,y=x0['grip']
  r=dict(source=matches(f)['output'],errors=errors,grip=[x,y],direction=[dx,dy],rate=size/80)
  a=angles(p,n);assert x0['start']['angles']==a
  p.mouse.move(x,y);p.keyboard.down('Shift');p.mouse.down()
  def move(d):p.mouse.move(x+d*dx,y+d*dy)
  samples=[]
  for d in [*range(1,41),*range(39,-1,-1),*range(-1,-41,-1),*range(-39,1)]:
   move(d);samples.append(angles(p,n))
  r['trace']=samples
  r['error']=max(abs(samples[j][i]-a[i]-d/4) for j,d in enumerate([*range(1,41),*range(39,-1,-1),*range(-1,-41,-1),*range(-39,1)]))
  r['isolated']=all(abs(t[1-i]-a[1-i])<.01 for t in samples)
  r['coverage']=sum(any(abs(t[i]-a[i]-d)<.49 for t in samples[:40]+samples[80:120]) for d in [*range(1,11),*range(-10,0)])
  move(20);r['before']=angles(p,n);p.keyboard.press('Escape');move(26);p.mouse.up();p.keyboard.up('Shift')
  r['late']=angles(p,n)
  r['cancel']=r['before']!=a and r['late']==a
  r['pass']=r['error']<=.65 and r['isolated'] and r['cancel'] and not errors
  path.write_text(json.dumps(r))
  print(n,side,round(r['rate'],3),r['coverage'],round(r['error'],2),r['pass'],flush=True)
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge',args=['--disable-accelerated-2d-canvas'])
  for n in sys.argv[1:] or cfg:
   for side in ['left','right']:test(b,n,side)
  b.close()
