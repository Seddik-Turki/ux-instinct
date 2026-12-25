from pathlib import Path
import sys
sys.path.append('../research-181')
from test import *
from PIL import ImageChops
def blue(p):
 c=p.locator('canvas:visible').first
 im=Image.open(io.BytesIO(c.screenshot(timeout=7800))).convert('RGB')
 r,g,b=im.split()
 mask=ImageChops.multiply(ImageChops.subtract(b,r).point(lambda v:255 if v>39 else 0),ImageChops.subtract(b,g).point(lambda v:255 if v>18 else 0))
 x,y=mask.size
 # Central half of the blue pixel distribution, robust to small isolated highlights.
 def median(img):
  h=img.histogram()
  pixels=img.load()
  vals=[(i,j) for j in range(0,y,2) for i in range(0,x,2) if pixels[i,j]]
  assert len(vals)>40
  return [sorted(t[k] for t in vals)[len(vals)//2] for k in [0,1]]+[h[255]]
 return median(mask)
def trial(p,name,r,view):
 p.set_default_timeout(5800)
 p.wait_for_timeout(1000)
 canvas=p.locator('canvas:visible').first
 if view=='top':
  before=sha(canvas.screenshot())
  pick(p,name,'top')
  p.wait_for_timeout(1050)
  r['view']=before!=sha(canvas.screenshot())
 else:r['view']=True
 pick(p,name,'piano')
 canvas.scroll_into_view_if_needed()
 p.wait_for_timeout(500)
 def capture():
  v=coords(p,name)
  return dict(values=v,xy=blue(p))
 def advance(key):
  for i in range(4):p.keyboard.press('Arrow'+key)
 steps=r['steps']=[capture()]
 valid=[]
 for key,other,axis,sign in [('Right','Left',0,1),('Up','Down',1,-1),('Left','Right',0,-1),('Down','Up',1,1)]:
  a=steps[-1]
  advance(key)
  b=capture()
  advance(other)
  c=capture()
  steps.extend([b,c])
  dx=[v-u for u,v in zip(a['xy'][:2],b['xy'][:2])]
  moved=change(a['values'],b['values'],1)
  correct=dx[axis]*sign>=4 and abs(dx[axis])>abs(dx[1-axis])
  returned=c['values']==a['values'] and max(abs(u-v) for u,v in zip(c['xy'][:2],a['xy'][:2]))<=3
  valid.append(dict(key=key,delta=dx,moved=moved,correct=correct,returned=returned))
 r['results']=valid
 r['pass']=r['view'] and all(v['correct'] and v['moved'] and v['returned'] for v in valid)
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for f in sorted(out.glob('show*.html')):
   if sys.argv[1] not in f.stem:continue
   for view in ['front','top']:
    dest=Path(f.stem+'.'+view)
    if dest.exists():continue
    with application(b,f,1280) as (tab,errors):
     r=dict(source=matches(f)['output'],errors=errors)
     try:trial(tab(),f.stem,r,view)
     except Exception as e:r['issue']=repr(e)[:180]
     dest.write_text(json.dumps(r))
     print(f.stem,view,r.get('view'),r.get('pass'),r.get('issue'),flush=True)
  b.close()
