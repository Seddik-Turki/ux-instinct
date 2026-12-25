from playwright.sync_api import sync_playwright
from pathlib import Path
import json
root=Path(__file__).resolve().parent
data=json.loads((root/'scores.json').read_text(encoding='utf8'))
with sync_playwright() as p:
 b=p.chromium.launch(channel='msedge')
 for width in (390,1280):
  page=b.new_page(viewport={'width':width,'height':820},offline=True)
  errs=[]
  page.on('pageerror',lambda e:errs.append(str(e)))
  page.goto((root/'Compare.html').as_uri())
  for group,rows in data.items():
   page.select_option('#group',group)
   page.select_option('#filter','all')
   assert page.locator('#list button').count()==len(rows)
   for k,row in enumerate(rows):
    page.locator('#list button').nth(k).click()
    assert page.locator('blockquote').inner_text()==row['brief']
    page.evaluate('document.querySelectorAll("details").forEach(d=>d.open=true)')
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
   page.select_option('#filter','miss')
   assert page.locator('#list button').count()==sum(not r['versions'][2]['match'] for r in rows)
  page.select_option('#group','unseen')
  page.select_option('#base','1')
  page.select_option('#filter','short')
  page.click('#next')
  assert page.locator('blockquote').inner_text()==data['unseen'][2]['brief']
  page.click('#prev')
  page.select_option('#filter','long')
  assert page.locator('#list button').count()==16
  assert not errs,errs
  print(width,'passed')
  page.close()
 b.close()
