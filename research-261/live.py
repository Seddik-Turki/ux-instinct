from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 p=b.new_page(viewport=dict(width=1280,height=930))
 p.goto('http://127.0.0.1:48731/261/Review')
 side=p.evaluate("sides[0]")
 for j,label in enumerate('AB'):
  p.click('#solo'+label)
  fr=p.locator('#panels>section>iframe').nth(j).content_frame
  for compact in [False,True]:
   p.wait_for_timeout(850)
   assert fr.locator('#fallback').is_visible()==(side!=j)
   assert fr.locator('canvas').is_visible()
   if j==side:
    assert fr.locator('canvas').evaluate("c=>!!c.getContext('webgl')")
    before=fr.locator('#x1').input_value()
    fr.locator('#card1 strong').first.click(timeout=4000)
    p.keyboard.press('ArrowRight')
    print(before,fr.locator('#x1').input_value(),flush=True)
   p.click('#phone')
 b.close()
