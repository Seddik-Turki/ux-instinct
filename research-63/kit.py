from buildreview import *
from playwright.sync_api import sync_playwright
import tempfile,zipfile
files=['Start.html','Loom-Review.html','Loom-fallback.html','Overlap.html','README.md','results.csv','atomic.md','reverse.csv']
dest=root/'Loom-Review-63.zip'
with zipfile.ZipFile(dest,'w') as z:
 for k in files:
  data=(root/k).read_bytes()
  assert not any(x in data.lower() for x in [b'codex_thread_id',b'c:\\users',b'c:/users',b'codexquotaguard'])
  z.writestr(zipfile.ZipInfo(k),data,compress_type=zipfile.ZIP_DEFLATED)
with tempfile.TemporaryDirectory() as td:
 with zipfile.ZipFile(dest) as z:
  assert z.testzip() is None
  z.extractall(td)
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for w in [390,1280]:
   page=b.new_page(offline=True,viewport={'width':w,'height':840})
   page.set_default_timeout(4700)
   errors=[]
   page.on('pageerror',lambda e:errors.append(str(e)[:200]))
   for i,n in enumerate([4,2,2]):
    page.goto((Path(td)/'Start.html').as_uri())
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    assert all((Path(td)/v).is_file() for v in page.locator('a').evaluate_all('as=>as.map(a=>a.getAttribute("href"))'))
    page.locator('section a').nth(i).click()
    page.wait_for_selector('#trial option',state='attached')
    assert page.locator('#trial option').count()==n
   for j in range(2):
    page.select_option('#trial',str(j))
    for k,l in enumerate('AB'):
     page.click('#solo'+l)
     f=page.locator('iframe').nth(k).content_frame
     f.get_by_text('Fitting',exact=True).first.click()
     page.wait_for_timeout(180)
     assert f.locator('textarea').input_value()=='Pattern 961'
     f.locator('textarea').fill('Ribbon 836')
     page.wait_for_timeout(490)
     f.locator('body').evaluate("e=>e.dataset.old='1'")
     page.click('[data-reopen="'+l+'"]')
     f.locator('body:not([data-old]) textarea').wait_for()
     page.wait_for_timeout(310)
     f.get_by_text('Fitting',exact=True).first.click()
     page.wait_for_timeout(270)
     assert f.locator('textarea').input_value()=='Ribbon 836',(j,l)
   assert not errors,errors
   page.close()
   print(w,'ready')
  b.close()
print(dest.name,dest.stat().st_size,hashlib.sha256(dest.read_bytes()).hexdigest())
