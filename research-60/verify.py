from playwright.sync_api import sync_playwright
from pathlib import Path
import json
root=Path(__file__).resolve().parent
data=json.loads((root/'scores.json').read_text(encoding='utf8'))
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for w in [390,1280]:
  page=b.new_page(offline=True,viewport=dict(width=w,height=850))
  err=[]
  page.on('pageerror',lambda e:err.append(str(e)))
  page.goto((root/'Compare.html').as_uri())
  for g,rows in data.items():
   page.select_option('#group',g)
   for m in [2,3]:
    page.select_option('#model',str(m))
    page.select_option('#base',str(m-2))
    page.select_option('#filter','miss')
    assert page.locator('#list button').count()==sum(not r['versions'][m]['match'] for r in rows)
    page.select_option('#filter','change')
    assert page.locator('#list button').count()==sum(r['versions'][m]['match']!=r['versions'][m-2]['match'] for r in rows)
    page.select_option('#filter','all')
    for i,r in enumerate(rows):
     page.evaluate("(j)=>document.querySelectorAll('#list button')[j].click()",i)
     assert page.locator('blockquote').inner_text()==r['brief']
     page.evaluate("document.querySelectorAll('details').forEach(d=>d.open=true)")
     assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
     for k,j in enumerate([m-2,m]):
      assert page.locator('section').nth(k).locator('code').all_text_contents()==r['versions'][j]['ids']
  assert not err
  print('Pass',w)
  page.close()
 b.close()
