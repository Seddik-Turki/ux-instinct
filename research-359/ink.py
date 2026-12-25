from workflow import *
from PIL import Image,ImageChops
import io
f=out/'show1-sol-nudge.html'
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 with application(b,f,1280) as (tab,errors):
  p=tab();p.wait_for_timeout(950)
  def shot(hide):
   css=p.add_style_tag(content=hide+'{visibility:hidden!important}')
   im=Image.open(io.BytesIO(p.screenshot(clip=dict(x=0,y=88,width=700,height=150)))).convert('RGB')
   css.evaluate('e=>e.remove()')
   return im
  both=shot('noscript')
  both.save('heading.png')
  empty=shot('.eyebrow,h1')
  def mask(sel):return ImageChops.difference(shot(sel),empty).convert('L').point(lambda x:255 if x>25 else 0)
  a=mask('h1');z=mask('.eyebrow')
  print(a.getbbox(),z.getbbox(),ImageChops.multiply(a,z).getbbox(),errors)
  assert a.getbbox() and z.getbbox() and not errors
 b.close()
