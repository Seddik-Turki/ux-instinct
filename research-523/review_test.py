from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for w in [390,1280]:
  p=b.new_page(viewport={'width':w,'height':900},offline=True)
  p.goto(Path('examples.html').resolve().as_uri())
  for i in range(3):
   p.locator('nav button').nth(i).click()
   for a in p.locator('section button').all():
    a.click()
    assert p.evaluate("async()=>{const p=document.querySelector('#shot');await p.decode();return p.naturalWidth===390 && p.naturalHeight===844 && innerWidth>=document.documentElement.scrollWidth}")
  print(w,'passed')
 b.close()
