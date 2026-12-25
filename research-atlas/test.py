from playwright.sync_api import sync_playwright
from pathlib import Path
import json,re
data=json.loads(Path('catalog.json').read_text(encoding='utf8'))
assert len({r['ref'] for r in data})==len(data)
assert all(r.get('companion','https://').startswith('https://') for r in data)
a=Path('holdout.md').read_text(encoding='utf-8-sig')
assert a.count('~~~text')+a.count(chr(96)*3+'text')==12
assert len(re.findall(r'^[1-4]\. ',a,re.M))==48
print(len(set(x['source'] for x in data if x['tier'] not in ('Description','Lead'))),'deep sources')
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge',headless=True)
 for w in [375,1280]:
  p=b.new_page(viewport={'width':w,'height':800})
  errors=[]
  p.on('pageerror',lambda err:errors.append(str(err)))
  p.set_default_timeout(3000)
  p.goto(Path('index.html').resolve().as_uri())
  def fits():assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
  fits()
  assert p.locator('article').count()==16
  p.click('#more')
  assert p.locator('article').count()==32
  p.select_option('#tier','Video frame')
  assert p.locator('article').count()==13
  p.select_option('#tier','Lead')
  assert '80 records' in p.inner_text('#count')
  p.click('button[type=reset]')
  p.fill('#q','xyznonexistent')
  assert 'No matches' in p.inner_text('#count')
  p.fill('#q','')
  p.check('#y')
  print(w,p.inner_text('#count'))
  p.click('header a')
  fits()
  p.click('#all');p.click('#next')
  assert 'None' in p.inner_text('#right') and 'All' in p.inner_text('#wrong')
  p.locator('#rows input').first.check()
  assert '1 of 4' in p.inner_text('#right')
  for i,txt in enumerate(['created','Green','Reconnected','pending']):
   p.select_option('#cause',index=i);p.click('#fix');assert txt in p.inner_text('#result')
  p.fill('#edit','opens at dusk');p.click('#undo')
  assert p.inner_text('#after')=='Gate opens at dusk' and p.inner_text('#before')=='Gate opens at noon'
  p.click('#reset');fits();assert not errors,errors
  print(w,'passed')
 b.close()
