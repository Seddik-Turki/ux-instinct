from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 p=b.new_page(viewport=dict(width=1280,height=920))
 p.goto('http://127.0.0.1:48731/262/Review')
 side=p.evaluate("sides[0]")
 for j,label in enumerate('AB'):
  p.click('#solo'+label)
  fr=p.locator('#panels>section>iframe').nth(j).content_frame
  for compact in [False,True]:
   p.wait_for_timeout(740)
   button=fr.locator('.object-button').nth(1)
   button.click(timeout=5000)
   assert button.get_attribute('aria-pressed')=='true'
   t=fr.locator('input[aria-label*="position in metres"]').nth(2)
   before=t.input_value()
   p.keyboard.press('ArrowRight')
   after=t.input_value()
   assert (before!=after)==(j==side),(label,before,after)
   p.keyboard.press('Control+z')
   assert t.input_value()==before
   p.keyboard.press('Control+Shift+z')
   assert t.input_value()==after
   print(label,compact,before,after,flush=True)
   p.click('#phone')
 b.close()
