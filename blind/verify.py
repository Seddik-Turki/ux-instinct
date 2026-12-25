from pathlib import Path
from playwright.sync_api import sync_playwright
import csv,json
rows=list(csv.DictReader(Path('builds.csv').open(encoding='utf-8-sig')))
assert len(rows)==96 and len({r['id'] for r in rows})==96
assert len({(r['model'],r['app'],r['host'],r['arm'],r['rep']) for r in rows})==96
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='chrome')
 p=b.new_page(viewport=dict(width=1312,height=960))
 errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
 p.goto(Path('Report.html').resolve().as_uri())
 assert p.locator('#trials tr').count()==16 and p.locator('#checks tr').count()==32
 assert p.locator('td button').count()==96
 print(p.locator('#summary').inner_text())
 for host in ['vercel','pro']:
  p.select_option('#host',host)
  for model in ['gpt-6.2-astra','gpt-6.1-sol']:
   p.select_option('#model',model)
   for app in ['player','ledger','rank','signup']:
    p.select_option('#app',app)
    assert p.locator('#trials tr').count()==1 and p.locator('#checks tr').count()==8
    for idx,arm in enumerate(['alone','skill']):
     rs=[r for r in rows if (r['app'],r['model'],r['host'],r['arm'])==(app,model,host,arm)]
     n=sum(int(r['score']) for r in rs)
     assert f'{n} / 24 checks' in p.locator('section').nth(idx).inner_text()
 p.locator('#reset').click()
 for btn in p.locator('td button').all():
  btn.click()
  assert p.locator('#popup').is_visible() and p.locator('#list div').count()==8
  assert int(btn.inner_text())==p.locator('#list b').count()
  p.keyboard.press('Escape')
 p.set_viewport_size(dict(width=390,height=844))
 assert p.evaluate("document.documentElement.scrollWidth<=innerWidth")
 assert not errors,errors
 b.close()
print('Verified 16 filters, 96 detail views and narrow viewport')
