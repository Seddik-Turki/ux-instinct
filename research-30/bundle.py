from pathlib import Path
from validate import *
from verify_tabs import check
import tempfile,zipfile,subprocess
files='README.md Review.html Two-tabs.html review.py review.template.html tabs.py validate.py verify_tabs.py UX-Instinct-v2.11.zip audit.py audit.json checked.json tabs-checked.json briefs.json pilot.py manifest.json freeze.json gallery.py harness.html lab.py extra.py real.py relay.py relay_extra.py folio.py history.py folio_overlap.py drift.py drift.json bundle.py'.split()
items=[root/x for x in files]
for d in (root,root.parent/'research-29'):
 for app in ['folio','relay']:
  for s in ['-astra-draft','-sol-skill']:
   for tail in ['.html','.json','390.png','1280.png']:
    items.append(d/'pilot'/(app+s+tail))
  items.extend(d.glob(app+'-sol-skill-*.json'))
z=root/'UX-Instinct-Round-30.zip'
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED) as w:
 for p in items:
  if p.suffix!='.png':assert b'c:\\users\\' not in p.read_bytes().lower(),p.name
  w.write(p,p.relative_to(root.parent))
with tempfile.TemporaryDirectory() as td:
 with zipfile.ZipFile(z) as w:
  assert not w.testzip()
  w.extractall(td)
 d=Path(td)/root.name
 with zipfile.ZipFile(d/'UX-Instinct-v2.11.zip') as w:w.extractall(d/'release')
 subprocess.run([sys.executable,'audit.py'],cwd=d,check=True)
 for py,html in [('review','Review'),('tabs','Two-tabs')]:
  f=d/(html+'.html')
  original=f.read_bytes()
  subprocess.run([sys.executable,py+'.py'],cwd=d,check=True)
  assert f.read_bytes()==original
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for w in [390,1280]:
   for name in ['Review.html','Two-tabs.html']:test(b,w,(d/name).as_uri())
   check(b,w,(d/'Two-tabs.html').as_uri())
  b.close()
print(len(items),z.stat().st_size,hashlib.sha256(z.read_bytes()).hexdigest())

