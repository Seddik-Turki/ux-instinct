from workflow import *
n='show2-astra-control'
f=out/(n+'.html')
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 with application(b,f,390) as (tab,errors):
  p=tab();p.wait_for_timeout(900)
  t=p.locator('.commission').nth(2)
  before=t.bounding_box()
  track=t.evaluate_handle("""e=>{while(e&&!(e.scrollWidth>e.clientWidth&&['scroll','auto'].includes(getComputedStyle(e).overflowX)))e=e.parentElement;return e}""")
  assert track.evaluate('e=>!!e')
  track.evaluate('e=>e.scrollLeft=e.scrollWidth')
  p.wait_for_timeout(820)
  after=t.bounding_box()
  assert after['x']+after['width']<=391
  t.click();p.wait_for_timeout(750)
  assert 'Winter Almanac' in p.locator('h1').first.inner_text()
  p.screenshot(path='mobile-winter.jpg',quality=85)
  print(before,after,errors)
 b.close()
