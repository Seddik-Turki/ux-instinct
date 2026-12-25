from make import *
from check import *
from pathlib import Path
import base64
base=Path.cwd()
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 results=[]
 for width in [390,1280]:
  p=b.new_page(viewport=dict(width=width,height=870))
  errors=[]
  p.on('pageerror',lambda e:errors.append(str(e)[:210]))
  assert p.goto('http://127.0.0.1:48731/435/Review').ok
  for j,c in enumerate('AB'):
   p.click('#solo'+c);p.wait_for_timeout(550)
   f=p.locator('#panels iframe').nth(j)
   z=f.element_handle().content_frame()
   t=show(z,name,'chat')
   t.click();p.keyboard.insert_text('Sample 76')
   p.get_by_role('button',name='Full screen '+c,exact=True).click()
   p.wait_for_function('!!document.fullscreenElement')
   assert val(t)=='Sample 76'
   t.click();t.press('End');p.keyboard.insert_text('!')
   p.evaluate('document.exitFullscreen()')
   p.wait_for_timeout(490);assert val(t)=='Sample 76!'
   p.click('#compareSize');p.click('#look'+c)
   possible={'initial','split'}
   for k in [m+'.'+step for m in ['suffix','prefix','replace'] for step in 'start first inherit second return undo peer redo both final reopen'.split()]:
    p.select_option('#lookWidth',k);p.evaluate("document.getElementById('photo').decode()")
    image=base64.b64decode(p.locator('#photo').get_attribute('src').split(',')[1])
    possible={s for s in possible if image==(base/'shots'/(s+'.'+k+'.jpg')).read_bytes()}
    assert possible and p.locator('#look').evaluate('e=>e.scrollWidth<=e.clientWidth+1')
   assert len(possible)==1
   results.append([width,c,33]);p.keyboard.press('Escape')
  assert not errors,errors
  p.close()
 b.close()
 Path('qa.json').write_text(json.dumps(results))
 print(results)


