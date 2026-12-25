from common import *
import io,math
from PIL import Image,ImageChops
def canvas(p):return p.locator('canvas:visible').first
def shot(p,delay=170):
 p.wait_for_timeout(delay)
 return sample(p)
def sample(p):
 c=canvas(p)
 c.scroll_into_view_if_needed()
 box=c.bounding_box()
 im=Image.open(io.BytesIO(c.screenshot(timeout=6000))).convert('RGB')
 channels=im.split()
 coords=[]
 for i in range(3):
  other=ImageChops.lighter(channels[(i+1)%3],channels[(i+2)%3])
  diff=ImageChops.subtract(channels[i],other)
  mask=diff.point(lambda x:255 if x>(20 if i==1 else 35) else 0)
  for rect in [(0,0,mask.width,6),(0,0,6,mask.height),(mask.width-6,0,mask.width,mask.height),(0,mask.height-6,mask.width,mask.height)]:mask.paste(0,rect)
  assert mask.histogram()[255]>80,('no stable mask',i)
  # Percentile bounds suppress small labels and highlights.
  def median(axis):
   proj=mask.resize((1,mask.height) if axis else (mask.width,1),Image.Resampling.BOX)
   counts=list(proj.tobytes())
   half=sum(counts)/2
   assert half
   for n,v in enumerate(counts):
    half-=v
    if half<=0:return n
  coords.append([round(box['x']+median(0),1),round(box['y']+median(1),1)])
 return coords
def inspect(tab,r,f):
 p=tab()
 p.wait_for_timeout(360)
 r['buttons']=p.locator('button:visible').evaluate_all("els=>els.map(e=>[e.innerText,e.title,e.getAttribute('aria-label')])")
 r['overflow']=p.evaluate('document.documentElement.scrollWidth>innerWidth')
 r['box']=canvas(p).bounding_box()
 p.screenshot(path=f.with_suffix('.png'))
 r['centers']=sample(p)
 print(f.stem,r['centers'],flush=True)
if __name__=='__main__':run(inspect,'.inspect')

