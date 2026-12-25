from playwright.sync_api import sync_playwright
from pathlib import Path
import json
dest=Path('live');dest.mkdir(exist_ok=True)
cfg=json.loads(Path('../research-488/selectors.json').read_text())
rows=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge',args=['--disable-accelerated-2d-canvas'])
 p=b.new_page(viewport={'width':1400,'height':970})
 p.set_default_timeout(7000)
 errors=[];p.on('pageerror',lambda e:errors.append(str(e)[:100]))
 p.goto('http://127.0.0.1:48731/514/Review')
 for i in range(4):
  p.select_option('#trial',str(i));p.click('#openLive')
  p.click('#land')
  for j,label in enumerate('AB'):
   p.click('#solo'+label)
   n,side=p.evaluate("j=>[records[index].id.split('fold491-')[1]+'-prior',Number(j===sides[index])]",j)
   frame=p.locator('#panels iframe').nth(j);frame.scroll_into_view_if_needed()
   f=frame.element_handle().content_frame()
   p.wait_for_timeout(730)
   assert f.evaluate('innerHeight===360&&innerWidth===680')
   f.evaluate('window.focus()')
   target=f.locator(cfg[n]['left'])
   for step in range(1,34):
    p.keyboard.press('Tab')
    if target.evaluate('e=>document.activeElement===e'):break
   else:raise RuntimeError([n,side,'focus'])
   p.wait_for_timeout(440)
   initial=float(target.input_value())
   p.keyboard.press('ArrowRight');p.wait_for_timeout(450)
   assert float(target.input_value())>initial
   y=target.evaluate('e=>e.getBoundingClientRect().bottom')
   frame.screenshot(path=dest/f'{n}-{side}.jpg',quality=86)
   print(n,side,step,y,flush=True)
   if side:assert abs(y-325)<2
   rows.append([n,side,step,y])
  p.click('#land')
 assert not errors,errors
 b.close()
Path('live.json').write_text(json.dumps(rows))
