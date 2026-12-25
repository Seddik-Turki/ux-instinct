from gallery import *
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for w in (390,1280):
  p=b.new_page(offline=True,viewport={'width':w,'height':900})
  p.set_default_timeout(2800)
  errors=[]
  p.on('pageerror',lambda e:errors.append(str(e)[:140]))
  p.goto((root.parent/'Changes.html').as_uri())
  assert p.locator('.entry').count()==10
  assert p.locator('#note').inner_text().startswith('10 of 10')
  p.click('[data-w="390"]')
  assert p.locator('#note').inner_text().startswith('9 of 10')
  assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
  p.select_option('#app','Alloy')
  p.select_option('#ver','2.8.2')
  assert p.locator('.entry').count()==1
  p.locator('.entry a').click()
  assert 'Alloy' in p.locator('option:checked').inner_text()
  p.click('#show')
  assert 'sol' in p.locator('#result').inner_text()
  assert not errors,errors
  print(w,'passed')
  p.close()
 b.close()
