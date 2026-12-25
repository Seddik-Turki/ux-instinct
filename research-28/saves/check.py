from twins import *
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for w in (390,1280):
  p=b.new_page(offline=True,viewport=dict(width=w,height=860))
  p.set_default_timeout(3500)
  errors=[]
  p.on('pageerror',lambda e:errors.append(str(e)[:130]))
  p.goto((root/'Proof-tabs.html').as_uri())
  results=[]
  for x in 'ab':
   p.click('#'+x)
   g=p.locator('article:visible')
   assert g.count()==1
   for j,msg in enumerate(['Amber thread','Blue thread']):
    fr=g.locator('iframe').nth(j).content_frame
    fr.get_by_role('button',name=re.compile('Loom studies',re.I)).first.click()
    fr.locator('textarea').first.fill(msg)
    g.locator('aside').filter(has_text=msg).wait_for()
   results.append('Amber thread' in g.locator('aside').inner_text())
   p.click('#reset')
   assert 'Blue thread' not in g.locator('aside').inner_text()
  assert sum(results)==1,results
  p.click('[data-v="A"]')
  p.click('#reveal')
  assert 'AB'[results.index(True)]==p.locator('[role=status]').inner_text()[-1]
  with p.expect_download() as d:p.click('#download')
  assert d.value.path().read_text().endswith('A,false')
  assert not errors,errors
  print(w,results)
  p.close()
 b.close()
