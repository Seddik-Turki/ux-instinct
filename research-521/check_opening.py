from pathlib import Path
exec(Path('repeat.py').read_text().split('with browser()')[0])
from PIL import Image,ImageChops
from io import BytesIO
with browser() as b:
 for n,_,_,_,file,r in jobs():
  if n!=509 or file.stem!='show2-astra-nudge':continue
  with extra.application(b,file,390) as (tab,errors):
   p=tab();p.bring_to_front();p.set_viewport_size(dict(width=390,height=844));p.wait_for_timeout(2200)
   def snap():
    p.wait_for_timeout(180)
    return Image.open(BytesIO(p.screenshot(animations='disabled'))).convert('RGB')
   last=snap()
   for i in range(8):
    if i==4:p.evaluate(pin)
    current=snap()
    bbox=ImageChops.difference(last,current).getbbox()
    print(i,bbox,p.evaluate('([x,y])=>document.elementFromPoint(x,y)?.tagName',bbox[:2]) if bbox else '')
    last=current
