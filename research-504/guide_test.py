from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for w in [390,1280]:
  p=b.new_page(viewport=dict(width=w,height=880))
  p.set_default_timeout(10000)
  assert p.goto('http://127.0.0.1:48731/').ok
  p.locator('#guide summary').focus();p.keyboard.press('Enter')
  a=p.locator('#guide a')
  assert a.count()==6 and a.first.is_visible()
  assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
  for link in a.all():
   path=link.get_attribute('href')
   assert Path('../research-'+path[1:]+'.html').exists(),path
   assert p.locator(f'main a[href="{path}"]').count()==1,path
  q=p.locator('input[type=search]')
  q.fill('xyznotareview123')
  assert p.locator('#empty').is_visible() and not a.first.is_visible()
  q.fill('Halftone');assert not p.locator('#empty').is_visible() and p.locator('main a:visible').count()
  q.fill('');assert a.first.is_visible()
  p.screenshot(path=f'guide-{w}.jpg',quality=75)
  print(w,'ok')
  p.close()
 b.close()
