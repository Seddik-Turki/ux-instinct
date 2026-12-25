from playwright.sync_api import sync_playwright
from pathlib import Path
import json
out=Path('live');out.mkdir(exist_ok=True)
rows=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge',args=['--disable-accelerated-2d-canvas'])
 p=b.new_page(viewport={'width':1400,'height':970})
 p.set_default_timeout(30000)
 errors=[];p.on('pageerror',lambda e:errors.append(str(e)[:150]))
 assert p.goto('http://127.0.0.1:48731/522/Review').ok
 for i in range(12):
  p.select_option('#trial',str(i));p.click('#design button >> nth=2');p.click('#openLive');p.click('#land')
  for j,label in enumerate('AB'):
   p.click('#solo'+label)
   side=p.evaluate("j=>Number(j===sides[index])",j)
   frame=p.locator('#panels iframe').nth(j);frame.scroll_into_view_if_needed()
   f=frame.element_handle().content_frame()
   target=f.locator('input[type=range]:visible').first
   target.wait_for()
   p.wait_for_timeout(560)
   assert f.evaluate('innerHeight===360&&innerWidth===680')
   f.evaluate('window.focus()')
   for step in range(1,40):
    p.keyboard.press('Tab')
    if target.evaluate('e=>document.activeElement===e'):break
   else:raise RuntimeError([i,side,'focus'])
   p.wait_for_timeout(300)
   initial=float(target.input_value())
   p.keyboard.press('ArrowRight');p.wait_for_timeout(330)
   assert float(target.input_value())==initial+1
   y=target.evaluate('e=>e.getBoundingClientRect().bottom')
   frame.screenshot(path=out/f'{i}-{side}.jpg',quality=86)
   print(i,side,step,y,flush=True)
   if side:assert 270<y<360
   rows.append([i,side,step,y])
  p.click('#land')
 assert not errors,errors
 b.close()
Path('live.json').write_text(json.dumps(rows))
