from pathlib import Path
from playwright.sync_api import sync_playwright
base=Path(__file__).resolve().parent
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='chrome')
 for width in [390,1120]:
  p=b.new_page(viewport=dict(width=width,height=940),device_scale_factor=.75)
  p.goto((base/'Report.html').as_uri())
  for i,n in [(2,4),(1,5),(0,9)]:
   p.locator('button').nth(i).click()
   assert p.locator('.scroll tbody tr').count()==n and p.locator('article').count()==3
   assert p.evaluate("document.documentElement.scrollWidth<=innerWidth")
  if width>500:p.screenshot(path=str(base/'preview.png'))
  p.close()
 b.close()
print('Both viewports passed all three filters')

