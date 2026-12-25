from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for w in [1280,390]:
  p=b.new_page(offline=True,viewport={'width':w,'height':900})
  p.set_default_timeout(2400)
  errors=[]
  p.on('pageerror',lambda e:errors.append(str(e)))
  p.goto((root/'Two-tabs.html').as_uri())
  results=[]
  for side in ['a','b']:
   p.click('#'+side)
   frames=p.locator('article:visible iframe')
   for i,note in enumerate(['Keep the lights on','Dim the lights']):
    f=frames.nth(i).content_frame
    f.locator('#needs').fill(note)
    f.get_by_role('button',name='Save draft').click()
    p.wait_for_timeout(350)
   if f.locator('#copy').count():
    f.locator('#copy').click()
    p.wait_for_timeout(300)
   saved=p.locator('article:visible aside').inner_text()
   results.append('Keep the lights on' in saved and 'Dim the lights' in saved)
   assert 'Dim the lights' in saved
  print(w,results,errors,flush=True)
  assert sum(results)==1 and not errors
  winner='AB'[results.index(True)]
  p.locator('[data-v="'+winner+'"]').click()
  p.click('#reveal')
  assert winner==p.locator('[role=status]').inner_text()[-1]
  with p.expect_download() as d:p.click('#download')
  assert d.value.path().read_text().endswith(winner+','+winner+',false')
  assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
  p.click('#reset')
  assert 'after you save' in p.locator('article:visible aside').inner_text()
  p.close()
 b.close()
