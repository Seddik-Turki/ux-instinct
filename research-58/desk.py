from pathlib import Path
root=Path(__file__).resolve().parent
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for w in [390,1280]:
  p=b.new_page(offline=True,viewport=dict(width=w,height=880))
  p.goto((root/'Start.html').as_uri())
  assert p.evaluate('Array.from(document.images).every(x=>x.naturalWidth===1280)')
  p.click('summary')
  assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
  for a in p.locator('a').all():
   path=(root/a.get_attribute('href')).resolve()
   assert path.is_file(),path
   assert path.parent in [root,root.parent/'research-60',root.parent/'research-61']
  p.click('summary')
  p.screenshot(path=root/f'Desk{w}.png',full_page=True)
  p.click('.primary')
  p.locator('#trial option').first.wait_for(state='attached')
  print(w,'links',p.locator('#trial option').count())
  p.goto((root/'Ballots.html').as_uri())
  assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
  assert p.locator('#files').count()==1
  p.close()
 b.close()
