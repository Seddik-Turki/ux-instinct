from verify import *
from PIL import Image,ImageChops
from io import BytesIO
with browser() as b:
 for k,p in each(b):
  assert k=='astra-1-control'
  p.set_viewport_size(dict(width=1280,height=860));p.wait_for_timeout(1700)
  prev=None
  for i in range(6):
   if i==2:tag=p.add_style_tag(content=change(k))
   if i==4:tag.evaluate('s=>s.remove()')
   p.wait_for_timeout(410)
   im=Image.open(BytesIO(p.screenshot())).convert('RGB')
   if prev:print(i,ImageChops.difference(im,prev).getbbox())
   prev=im
  print('media',p.evaluate('matchMedia("(min-width:640px) and (max-height:450px)").matches'))
  break
