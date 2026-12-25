from pathlib import Path
import sys,io
sys.path.insert(0,str(Path('../research-264').resolve()))
from scout import *
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for w in [1280,390]:
  p=b.new_page(viewport=dict(width=w,height=920))
  p.set_default_timeout(8000)
  for j,label in enumerate('AB'):
   p.goto('http://127.0.0.1:48731/268/Review')
   side=p.evaluate('sides[0]')
   p.click('#solo'+label)
   fr=p.locator('#panels>section>iframe').nth(j).content_frame
   c=fr.locator('canvas')
   c.scroll_into_view_if_needed()
   p.wait_for_timeout(2700)
   assert not fr.locator('#fallback').is_visible()
   fr.get_by_role('button',name='Front',exact=True).click()
   p.wait_for_timeout(1300)
   im=Image.open(io.BytesIO(c.screenshot())).convert('RGB')
   pts=[(x,y) for x in range(im.width) for y in range(im.height) if (pix:=im.getpixel((x,y)))[2]>135 and pix[2]>pix[1]+24 and pix[2]>pix[0]+44]
   assert len(pts)>30
   x,y=[sorted(v[k] for v in pts)[len(pts)//2] for k in (0,1)]
   def pose():return fr.locator('.row .coord').all_inner_texts()
   before=pose()
   assert len(before)==6
   c.click(position=dict(x=x,y=y))
   p.keyboard.press('ArrowRight')
   p.wait_for_timeout(340)
   after=pose()
   print(w,j==side,x,y,before,after,flush=True)
   if j==side: assert before[2:4]!=after[2:4]
   p.keyboard.press('Control+z')
   p.wait_for_timeout(300)
   assert pose()==before
  p.close()
 b.close()
