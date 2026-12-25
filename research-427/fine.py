from probe import *
fineKeys=['start','forward','middle','reverse','back','escape','late']
def trial(b,n,side,vertical=False,shift=True):
 m=('fine' if shift else 'coarse')+('up' if vertical else '')+side
 path=dest/(n+'.'+m+'.json')
 if path.exists():return
 f=out/(n+'.html')
 with application(b,f,1280) as (tab,errors):
  p=tab();p.wait_for_timeout(800)
  for k,t in zip(fields,['Pearl foil. ','Fold twice. ','Proof 96.']):insert(p,n,k,t)
  ready(p)
  x,y,dx,dy=grips[n][side]
  i=int(side=='right')
  r=dict(source=matches(f)['output'],errors=errors,grip=[x,y],paths={})
  def snap(k):
   p.wait_for_timeout(240)
   r[k]=dict(angles=angles(p,n),values=readall(p,n),sha=sha(p.screenshot(path=path.with_suffix('.'+k+'.jpg'),quality=75)))
  p.mouse.move(x,y);snap('start')
  if shift:p.keyboard.down('Shift')
  p.mouse.down()
  move=lambda j:p.mouse.move(x if vertical else x+j,y-j if vertical else y)
  for d,keys in [(1,['forward','middle']),(-1,['reverse','back'])]:
   frames=[]
   for steps,k in zip([range(1,41),range(39,-1,-1)],keys):
    for j in steps:
     move(d*j);frames.append(angles(p,n))
    snap(k)
   r['paths'][str(d)]=frames
  move(20);r['interrupted']=angles(p,n)
  p.keyboard.press('Escape');snap('escape');move(23);p.mouse.up();p.keyboard.up('Shift');snap('late')
  initial=r['start']['angles'];a=initial[i]
  seq=[v for frames in r['paths'].values() for v in frames[:40]]
  targets=[t for t in range(-10,11) if t]
  r.update(coverage=sum(any(abs(v[i]-a-t)<.49 for v in seq) for t in targets),
   isolated=all(abs(v[1-i]-initial[1-i])<.01 for v in seq),
   retrace=all(r[k]['angles']==initial for k in ['middle','back']),
   canceled=r['interrupted']!=initial and all(r[k]['angles']==initial for k in ['escape','late']),
   text=all(r[k]['values']==r['start']['values'] for k in fineKeys))
  path.write_text(json.dumps(r))
  print(n,m,r['coverage'],[r[k]['angles'] for k in fineKeys],r['canceled'],errors,flush=True)
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge',args=['--disable-accelerated-2d-canvas'])
  for n in sys.argv[1:] or cfg:
   for side in ['left','right']:
    for vertical,shift in [(False,True),(True,True),(False,False),(True,False)]:trial(b,n,side,vertical,shift)
  b.close()
