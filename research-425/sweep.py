from create import *
from common import application,sync_playwright
from collections import Counter
def angles(p):return p.evaluate("[0,1].map(i=>+document.getElementById('range-'+i).value)")
def ready(tab):
 p=tab();p.wait_for_timeout(650);p.evaluate('window.scrollTo(0,0)');return p
grips=json.loads((old/'grips.json').read_bytes())[name]
def sweep(b,k):
 with application(b,here/'cases'/(k+'.html'),1280) as (tab,errors):
  p=ready(tab);r=[]
  for i,side in enumerate(('left','right')):
   x,y,dx,dy=grips[side]
   for d in [0,1,-1]:
    a=angles(p);assert a==[-23,31],a
    if d:p.keyboard.down('Shift')
    p.mouse.move(x,y);p.mouse.down()
    trace=[]
    size=40 if d else 12
    for j in [*range(size+1),*range(size-1,-1,-1)]:
     p.mouse.move(x+j*d if d else x+j*dx/size,y if d else y+j*dy/size)
     v=angles(p);assert v[1-i]==a[1-i],v
     trace.append(v[i]-a[i])
    p.mouse.up()
    if d:p.keyboard.up('Shift')
    assert angles(p)==a and trace==trace[::-1],trace
    counts=Counter(trace[:size+1]);assert not errors,errors
    r.append(dict(side=side,direction=d,path=trace,widths=[counts[j*d] for j in range(1,11)]))
    print(k,side,d,trace[:6],trace[size],flush=True)
  (here/(k+'.json')).write_text(json.dumps(r))
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge',args=['--disable-accelerated-2d-canvas'])
  for k in apps:sweep(b,k)
  b.close()
