from ui import *
from PIL import Image,ImageChops
from io import BytesIO
# centers picked visually at the original desktop size, in units of 1/2.5
points=[(102,233,170,52),(108,209,158,48),(102,241,165,49),(103,239,161,44),(120,222,204,65),(121,235,161,53),(136,226,195,63),(135,199,183,61)]
def pose(p):return p.locator('input[type=range]:visible').evaluate_all('es=>es.map(e=>Number(e.value))')
def drag(p,x,y,dx,cancel):
 p.mouse.move(x,y);p.mouse.down();p.mouse.move(x+dx,y,steps=12);p.wait_for_timeout(220)
 mid=pose(p)
 if cancel:p.keyboard.press('Escape')
 p.mouse.up();p.wait_for_timeout(320)
 return [mid,pose(p)]
def check(b,i,f):
 with application(b,f,1280) as (tab,errors):
  p=tab();p.wait_for_timeout(870)
  a=pose(p)
  assert len(a)==2
  d={'sha':sha(f.read_bytes()),'initial':a,'errors':errors}
  left,right,y,bgx=[round(t*2.5) for t in points[i]]
  for j,x in enumerate((left,right)):
   k=['left','right'][j]
   d[k]=dict(start=pose(p),cancel=drag(p,x,y,38 if j==0 else -38,True))
   d[k]['before']=pose(p)
   d[k]['release']=drag(p,x,y,28 if j==0 else -28,False)
  def capture(tag):
   data=p.screenshot(path=f'{i}-{tag}.png')
   return Image.open(BytesIO(data)).convert('RGB').crop((left-25,y-62,right+25,y+62))
  if i in [5,7]:
   p.get_by_role('button',name=re.compile('^Orbit')).first.click(timeout=3000)
  p.mouse.move(bgx,y);p.wait_for_timeout(240)
  im=capture('before');d['orbitStart']=pose(p)
  d['orbit']=drag(p,bgx,y,64,False)
  after=capture('after')
  d['changedPixels']=sum(1 for rgb in ImageChops.difference(im,after).getdata() if max(rgb)>16)
  Path(f'{i}-drag.json').write_text(json.dumps(d))
  print(i,d['changedPixels'],flush=True)
if __name__=='__main__':
 with browser() as b:
  for i,f in enumerate(files):
   if not Path(f'{i}-drag.json').exists():check(b,i,f)
