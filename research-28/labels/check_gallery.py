from gallery import *
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 results={}
 for w in [390,1280]:
  p=b.new_page(offline=True,viewport={'width':w,'height':860})
  p.set_default_timeout(3200)
  errors=[]
  p.on('pageerror',lambda e:errors.append(str(e)[:100]))
  p.goto((root/'Proof.html').as_uri())
  total=p.locator('option').count()
  assert total>0
  result=[]
  for i in range(total):
   p.select_option('#trial',str(i))
   p.click('#both')
   p.wait_for_timeout(400)
   title=p.locator('option:checked').text_content()
   row=dict(trial=title,views=[])
   for j in range(2):
    p.click('#solo'+'AB'[j])
    f=p.locator('iframe').nth(j).content_frame
    n=f.locator('button:visible,input:visible,canvas:visible,[contenteditable=true]').count()
    assert n>0
    row['views'].append(dict(actions=n,overflow=f.locator('html').evaluate('e=>e.scrollWidth>e.clientWidth')))
   p.click('#design button:last-child')
   p.click('#behavior button:nth-child(2)')
   p.click('#show')
   assert 'Skill on' in p.locator('#result').inner_text()
   assert p.evaluate("document.documentElement.scrollWidth<=innerWidth")
   result.append(row)
  with p.expect_download() as d:p.click('#export')
  lines=d.value.path().read_text().splitlines()
  assert len(lines)==total+1 and all(row.endswith('Tie,false,B,false') for row in lines[1:])
  assert not errors,errors
  results[w]=result
  print(w,total,errors,flush=True)
  p.close()
 b.close()
 (root/'gallery-check.json').write_text(json.dumps(results,indent=2))
