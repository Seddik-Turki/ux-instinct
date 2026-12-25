import sys,math
from pathlib import Path
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'research-423'))
from probe import *
folder=here/'traces'
folder.mkdir(exist_ok=True)
def trial(b,f,m):
 n=f.stem;base=f.parent.parent
 path=folder/(base.name+'-'+n+'.'+m+'.json')
 if path.exists():return
 cfg[n]=read(base/'selectors.json')[n]
 x,y,dx,dy=g=read(base/'grips.json')[n][m]
 length=math.hypot(dx,dy)
 r=dict(source=matches(f)['output'],panel=m,grip=g,samples=[])
 with application(b,f,1280) as (tab,errors):
  p=tab();p.wait_for_timeout(800)
  for k,t in zip(fields,['Pearl foil. ','Fold twice. ','Proof 96.']):
   if k=='chat' and cfg[n].get('noChat'):show(p,n,'label')
   else:insert(p,n,k,t)
  ready(p)
  def sample(i,dist):
   p.wait_for_timeout(90)
   a=angles(p,n)
   point=dict(px=dist,angles=a)
   if i in [0,1,2,7,13,19,25,26]:
    point['sha']=sha(p.screenshot(path=path.with_suffix('.'+str(i)+'.jpg'),quality=79))
   r['samples'].append(point)
  p.mouse.move(x,y);sample(0,0);p.mouse.down();sample(1,0)
  for i,d in enumerate([*range(2,25,2),*range(22,-1,-2)],2):
   p.mouse.move(x+d*dx/length,y+d*dy/length);sample(i,d)
  p.mouse.up();sample(26,0)
  assert not errors,errors
 a=[q['angles'][int(m=='right')] for q in r['samples']]
 o=[q['angles'][int(m=='left')] for q in r['samples']]
 r.update(first=abs(a[2]-a[0]),peak=max(abs(v-u) for u,v in zip(a,a[1:])),extent=max(abs(v-a[0]) for v in a),other=max(abs(v-o[0]) for v in o),release=abs(a[-1]-a[0]),back=abs(a[-2]-a[0]),hysteresis=max(abs(a[i]-a[26-i]) for i in range(1,14)))
 path.write_text(json.dumps(r));print(path.name,a,flush=True)
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge',args=['--disable-accelerated-2d-canvas'])
 for base in [root.parent/'research-419',root]:
  for f in sorted((base/'outputs').glob('*.html')):
   for m in ['left','right']:trial(b,f,m)
 b.close()
