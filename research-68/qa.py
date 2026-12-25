from playwright.sync_api import sync_playwright
from pathlib import Path
import zipfile,tempfile,csv
with tempfile.TemporaryDirectory() as tmp,zipfile.ZipFile('UX-Instinct-68-Review.zip') as z,sync_playwright() as pw:
 z.extractall(tmp)
 b=pw.chromium.launch(channel='msedge')
 for w in [390,1280]:
  p=b.new_page(offline=True,viewport=dict(width=w,height=850))
  errors=[]
  p.on('pageerror',lambda e:errors.append(str(e)))
  p.goto((Path(tmp)/'Start.html').as_uri())
  p.set_default_timeout(3500)
  assert p.locator('option').count()==47
  for a in p.locator('a').all():assert (Path(tmp)/a.get_attribute('href')).is_file()
  p.click('[data-pick=A]')
  p.click('#reveal')
  assert '2.16.0' in p.inner_text('#result')
  p.click('#next')
  assert not p.inner_text('#result')
  p.click('#mode')
  assert 'python' in p.inner_text('main')
  p.click('[data-pick=B]')
  p.reload()
  with p.expect_download() as ev:p.click('#export')
  rows=list(csv.DictReader(ev.value.path().read_text().splitlines()))
  assert len(rows)==47 and rows[0]['vote']=='A' and rows[0]['after_reveal']=='false' and rows[1]['view']=='hint'
  assert p.evaluate("""()=>cases.every((v,n)=>{i=n;draw();return document.documentElement.scrollWidth<=innerWidth})""")
  for index in range(5):
   p.locator('footer nav a').nth(index).click()
   p.locator('body').wait_for()
   if index>=3:p.locator('iframe').first.content_frame.locator('canvas').wait_for(state='attached')
   else:assert p.locator('nav a').count()>=3
   p.go_back()
  assert not errors,errors
  p.close()
  print(w,'passed')
 b.close()
