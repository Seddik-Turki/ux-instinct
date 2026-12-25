from common import *
from PIL import Image
import io
def locate(p):
 c=p.locator('canvas:visible').first
 c.scroll_into_view_if_needed()
 p.wait_for_timeout(160)
 b=c.bounding_box()
 im=Image.open(io.BytesIO(p.screenshot())).convert('RGB')
 points=[]
 for x in range(max(int(b['x']),0),min(int(b['x']+b['width']),im.width),2):
  for y in range(max(int(b['y']),0),min(int(b['y']+b['height']),im.height),2):
   r,g,blue=im.getpixel((x,y))
   if blue>r+39 and blue>g+18:points.append((x,y))
 # Exclude navy floors when enough brighter blue pixels remain.
 bright=[(x,y) for x,y in points if im.getpixel((x,y))[2]>145]
 if len(bright)>=40:points=bright
 if not points:return None
 x=sorted(v[0] for v in points)[len(points)//2]
 y=sorted(v[1] for v in points)[len(points)//2]
 return [*min(points,key=lambda z:(z[0]-x)**2+(z[1]-y)**2),len(points)]
def scout(p,f,w,errors):
 p.wait_for_timeout(820)
 d=dict(source=matches(f)['output'],text=p.locator('body').inner_text(),errors=errors,overflow=p.evaluate('document.documentElement.scrollWidth>innerWidth+1'))
 d['controls']=p.locator('button:visible,[role=button]:visible,input:visible,[contenteditable=true]:visible,select:visible,[tabindex]:visible').evaluate_all("es=>es.map(e=>[e.tagName,e.id,e.className,e.getAttribute('aria-label')||e.title,(e.innerText||e.value||'').slice(0,45)])")
 d['point']=locate(p) if p.locator('canvas:visible').count() else None
 p.screenshot(path=f.with_suffix('.'+str(w)+'.jpg'),quality=88)
 f.with_suffix('.'+str(w)).write_text(json.dumps(d))
 print(f.stem,w,d['point'],errors[:1],flush=True)
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for f in out.glob('show*.html'):
   if not f.with_suffix('.json').exists():continue
   matches(f)
   for w in [1280,390,320,600,768]:
    if f.with_suffix('.'+str(w)).exists():continue
    with application(b,f,w) as (tab,errors):scout(tab(),f,w,errors)
  b.close()
