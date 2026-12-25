from compare import *
from PIL import Image
import io
def blue(c):
 im=Image.open(io.BytesIO(c.screenshot())).convert('RGB')
 pts=[(x,y) for x in range(0,im.width,2) for y in range(0,im.height,2) if (p:=im.getpixel((x,y)))[2]>max(145,p[0]+39,p[1]+18)]
 assert pts
 x,y=[sorted(d)[len(pts)//2] for d in zip(*pts)]
 return min(pts,key=lambda z:(z[0]-x)**2+(z[1]-y)**2)
checks=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for w in [1280,390]:
  p=b.new_page(viewport=dict(width=w,height=860))
  p.set_default_timeout(11000)
  assert p.goto('http://127.0.0.1:48731/224/Review').ok
  for index in range(2):
   p.select_option('#trial',str(index))
   assert not p.locator('#result').inner_text().strip()
   for j in [0,1]:
    p.click('#solo'+'AB'[j])
    p.wait_for_timeout(850)
    fr=p.locator('#panels>section>iframe').nth(j).content_frame
    fixed=p.evaluate('j=>j===sides[index]',j)
    r=dict(width=w,side=j,trial=index,fixed=fixed)
    if index==0:
     c=fr.locator('canvas:visible').first
     c.scroll_into_view_if_needed()
     x,y=blue(c)
     c.click(position=dict(x=x,y=y))
     def coords():return fr.locator('.exhibit .coords b').all_text_contents()
     r['start']=coords()
     p.keyboard.press('ArrowRight')
     p.wait_for_timeout(310)
     r['after']=coords()
     p.keyboard.press('Control+z')
     p.wait_for_timeout(310)
     r['undo']=coords()
     r['match']=len(r['start'])==6 and (r['start'][2:4]!=r['after'][2:4])==fixed and r['undo']==r['start']
    else:
     fr.locator('#offline').click()
     p.wait_for_timeout(450)
     chat=fr.frame_locator('iframe.chat-frame:visible').first
     field=chat.locator('textarea')
     field.click()
     p.keyboard.insert_text('Signal 419')
     p.wait_for_timeout(350)
     chat.locator('#send').click()
     p.keyboard.type('Next paragraph',delay=32)
     p.wait_for_timeout(420)
     r['draft']=field.input_value()
     r['copies']=fr.locator('.transcript:visible').inner_text().count('Signal 419')
     r['match']=r['draft']==('Next paragraph' if fixed else 'Signal 419Next paragraph') and r['copies']==1
    checks.append(r)
    print(r,flush=True)
    Path('live.json').write_text(json.dumps(checks))
   p.click('#both')
  p.close()
 b.close()
assert len(checks)==8 and all(r['match'] for r in checks)
