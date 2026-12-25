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
  p.goto((root/'Replay.html').as_uri())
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
    if i==0:
     section=p.locator('section').nth(j)
     f.locator('[data-view="Stage"]').click()
     f.locator('#draft').fill('Lights')
     section.get_by_text('Hold next write',exact=True).click()
     section.get_by_text('Waiting for a write',exact=True).wait_for()
     f.locator('#submit').click()
     section.get_by_text('Write on hold',exact=True).wait_for()
     f.locator('[data-view="Sound"]').click()
     f.locator('#draft').fill('Ready')
     section.get_by_text('Release',exact=True).click()
     p.wait_for_timeout(450)
     assert f.locator('#draft').input_value()=='Ready'
     f.locator('[data-view="Stage"]').click()
     p.wait_for_timeout(220)
     print(w,j,f.locator('#draft').input_value(),f.locator('#messages').inner_text().count('Lights'),flush=True)
    if i==1:
     assert f.locator('.name').count()==5
     assert f.locator('canvas').first.evaluate('e=>e.getContext("2d").getImageData(0,0,e.width,e.height).data.some((v,i)=>i%4===3&&v>0)')
    n=f.locator('button:visible,input:visible,canvas:visible,[contenteditable=true]').count()
    assert n>0
    row['views'].append(dict(actions=n,overflow=f.locator('html').evaluate('e=>e.scrollWidth>e.clientWidth')))
   p.click('#design button:last-child')
   p.click('#behavior button:nth-child(2)')
   p.click('#show')
   assert '2.10.6 on' in p.locator('#result').inner_text()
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
 (root/'retry-check.json').write_text(json.dumps(results,indent=2))
