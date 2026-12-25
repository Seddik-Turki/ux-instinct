from pathlib import Path
import tempfile,zipfile,hashlib
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
items=[root/'Start.html']
for n,f in [(30,'Two-tabs'),(31,'Review'),(32,'Review'),(33,'Review'),(33,'Results'),(34,'Review'),(35,'Diagnostic'),(36,'Review'),(37,'Review')]:
 items.append(root.parent/f'research-{n}'/(f+'.html'))
d=root.parent/'research-33'
items.extend(d/'pilot'/p.name for p in (d/'pilot').glob('*.png'))
items.extend(d/f for f in ['README.md','protocol.md','matrix.csv'])
dest=root/'UX-Instinct-Review-Kit.zip'
with zipfile.ZipFile(dest,'w',zipfile.ZIP_DEFLATED) as z:
 for file in items:z.writestr('Start.html',file.read_text(encoding='utf8').replace('../research-','research-').replace('href="Review.html"','href="research-37/Review.html"')) if file.name=='Start.html' else z.write(file,file.relative_to(root.parent))
with tempfile.TemporaryDirectory() as td:
 folder=Path(td)
 with zipfile.ZipFile(dest) as z:
  assert not z.testzip()
  z.extractall(folder)
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for w in [390,1280]:
   p=b.new_page(viewport=dict(width=w,height=860),offline=True)
   p.set_default_timeout(3600)
   errors=[]
   p.on('pageerror',lambda e:errors.append(str(e)[:80]))
   for u in [root/'Start.html',folder/'Start.html']:
    p.goto(u.as_uri())
    p.click('summary')
    assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
    links=p.locator('a').evaluate_all('a=>a.map(x=>x.href)')
    assert len(links)==9
    for link in links:
     p.goto(link)
     if link.endswith('Results.html'):
      p.wait_for_function("()=>document.images.length>0&&Array.from(document.images).every(im=>im.naturalWidth>0)")
     else:p.locator('iframe').first.wait_for(state='visible')
   assert not errors,errors
   p.close()
   print('passed',w,flush=True)
  b.close()
print(len(items),dest.stat().st_size,hashlib.sha256(dest.read_bytes()).hexdigest())

