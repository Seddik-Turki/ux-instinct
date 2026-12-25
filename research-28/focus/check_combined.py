from gallery import *
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 summary={}
 for w in [390,1280]:
  page=b.new_page(viewport=dict(width=w,height=900),offline=True)
  page.set_default_timeout(2700)
  errors=[]
  page.on('pageerror',lambda e:errors.append(str(e)[:100]))
  page.goto((root.parent/'Review.html').as_uri())
  count=page.locator('option').count()
  assert count>=6
  rows=[]
  for i in range(count):
   if i:page.click('#next')
   page.click('#both')
   page.wait_for_timeout(230)
   key=page.locator('option:checked').inner_text()
   pair=[]
   for j in range(2):
    f=page.locator('iframe').nth(j).content_frame
    assert f.locator('body').is_visible()
    actionable=f.locator('button:visible').count()
    pair.append(actionable)
    assert actionable,(i,j)
    if 'Alloy' in key:
     f.locator('button.row').first.click()
     f.locator('#frame').click()
     f.locator('#overview').click()
   page.click('#soloA')
   assert page.locator('iframe:visible').count()==1
   page.click('section.active button')
   assert page.locator('iframe:visible').count()==2
   page.click('#design button:nth-child(2)')
   page.click('#behavior button:last-child')
   page.click('#show')
   assert 'Skill on' in page.locator('#result').inner_text()
   rows.append(dict(name=key,buttons=pair,overflow=page.evaluate('document.documentElement.scrollWidth>innerWidth')))
  with page.expect_download() as pending:page.click('#export')
  lines=pending.value.path().read_text().splitlines()
  assert len(lines)==count+1 and all(x.endswith('B,false,Tie,false') for x in lines[1:])
  assert len(set(x.split(',')[0] for x in lines[1:]))==count
  summary[w]=dict(rows=rows,errors=errors)
  print(w,count,errors,[x['name'] for x in rows if x['overflow']],flush=True)
  page.close()
 b.close()
 (root/'combined-check.json').write_text(json.dumps(summary,indent=2))
