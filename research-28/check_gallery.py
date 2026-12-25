from gallery import *
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for width in (390,1280):
  p=b.new_page(viewport=dict(width=width,height=900),offline=True)
  p.set_default_timeout(2600)
  errors=[]
  p.on('pageerror',lambda e:errors.append(str(e)))
  p.goto((root/'Model-AB.html').as_uri())
  for i in range(p.locator('option').count()):
   p.select_option('#trial',str(i))
   p.click('#both')
   p.wait_for_timeout(350)
   assert len(p.frames)==3
   for j in range(2):
    f=p.frame_locator('iframe').nth(j)
    if i==0:
     f.locator('#draft').fill('Queued test')
     f.locator('#draft').press('Enter')
     assert 'Queued test' in f.locator('#outbox').inner_text()
    if i==1:assert f.locator('#copy').is_visible()
   p.click('#soloA')
   assert p.locator('iframe:visible').count()==1
   p.click('#soloB')
   p.click('#design button:first-child')
   p.click('#behavior button:last-child')
   p.click('#show')
   assert 'Skill on' in p.locator('#result').inner_text()
   assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
  with p.expect_download() as pending:p.click('#export')
  lines=pending.value.path().read_text().splitlines()
  assert len(lines)==3 and all(x.endswith('A,false,Tie,false') for x in lines[1:])
  assert not errors,errors
  print(width,'gallery passed')
  p.close()
 b.close()
