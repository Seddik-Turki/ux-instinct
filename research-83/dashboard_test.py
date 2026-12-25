from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for w in (390,1280):
  p=b.new_page(offline=True,viewport=dict(width=w,height=850))
  p.goto(Path('Results.html').resolve().as_uri())
  for metric in ['uncached','cached','outputTokens','inputTokens']:
   p.select_option('#metric',metric)
   assert p.locator('.bar').count()==6
   assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
  assert '19,183' in p.inner_text('main') or p.locator('strong').count()==6
  print('results',w,'ok')
  p.close()
 b.close()
