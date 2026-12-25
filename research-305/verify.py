from pathlib import Path
import sys
lab=Path.cwd()
sys.path.insert(0,str(lab.parent/'research-284'))
from test import *
rows=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for width in [1280,390]:
  p=b.new_page(viewport={'width':width,'height':856})
  p.set_default_timeout(6500)
  errors=[]
  p.on('pageerror',lambda e:errors.append(str(e)[:120]))
  if '--prep' in sys.argv:
   p.route('**/*',lambda r:r.fulfill(content_type='text/html',body=get(lab/'Review.html')))
   p.goto('http://127.0.0.1/')
  else:assert p.goto('http://127.0.0.1:48731/305/Review').ok
  for i in range(2):
   name='show'+str(i+1)+'-astra-control'
   p.select_option('#trial',str(i))
   selected=p.evaluate('sides[index]')
   p.click('#both')
   for h,w in [(320,568),(375,667),(360,720)]:
    p.select_option('#size',label=f'{w} × {h}')
    p.wait_for_timeout(750)
    assert p.evaluate("document.documentElement.scrollWidth<=innerWidth+1")
    if w==568 and not i:p.screenshot(path=lab/('check'+str(width)+'.png'))
    for j in [0,1]:
     fr=p.locator('#panels iframe').nth(j)
     z=fr.element_handle().content_frame()
     assert z.evaluate('[innerWidth,innerHeight]')==[w,h]
     if j!=selected:continue
     m=read(lab/(name+'.'+str(w)+'.json'))['mask']
     c=z.locator('canvas:visible').first
     fr.scroll_into_view_if_needed()
     p.wait_for_timeout(300)
     rect=fr.bounding_box()
     x,y=m['center'][:2]
     start=coords(z,name)
     p.mouse.click(rect['x']+(x+.5)*rect['width']/w,rect['y']+(y+.5)*rect['height']/h)
     p.keyboard.press('ArrowRight')
     moved=coords(z,name)
     assert change(start,moved,1),(width,i,w,start,moved)
     p.keyboard.press('Control+z')
     p.wait_for_timeout(320)
     # Restore starting state regardless of the generated app's Undo support.
     p.click('#reset')
     p.wait_for_timeout(900)
     assert not errors,errors
     rows.append([width,i,w])
     print(rows[-1],flush=True)
  p.close()
 b.close()
assert len(rows)==12
Path('live.json').write_text(json.dumps(rows))
