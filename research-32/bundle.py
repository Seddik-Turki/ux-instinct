from verify import *
from pathlib import Path
import zipfile,tempfile,subprocess
old=root.parent/'research-29'
items=[root/f for f in 'README.md Review.html review.py review.template.html verify.py UX-Instinct-v2.11.2.zip audit.py briefs.json pilot.py manifest.json freeze.json gallery.py harness.html lab.py extra.py real.py manual-diagnostic.html test_id.py folio.py history.py folio_overlap.py save_boundary.py decisions.py drift.py bundle.py'.split()]
items+=list(root.glob('*.json'))
prev=root.parent/'research-31'
items+=[prev/f for f in 'decisions.py save_boundary.py history.py folio.py extra.py lab.py real.py gallery.py harness.html'.split()]
for app,prev,draft in [('folio',prev,'astra')]:
 for d in [root,prev]:
  for arm in ['-'+draft+'-draft','-sol-skill']+(['-sol-control','-astra-skill'] if app=='axis' and d==old else []):
   for suffix in ['.html','.json','390.png','1280.png']:
    f=d/'pilot'/(app+arm+suffix)
    if f.exists():items.append(f)
  items+=list(d.glob(app+'-sol-skill-*.json'))
items=sorted(set(items))
z=root/'UX-Instinct-Round-32.zip'
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED) as w:
 for p in items:
  if p.suffix!='.png':assert b'c:\\users\\' not in p.read_bytes().lower(),p.name
  w.write(p,p.relative_to(root.parent))
with tempfile.TemporaryDirectory() as td:
 with zipfile.ZipFile(z) as w:
  assert not w.testzip()
  w.extractall(td)
 d=Path(td)/root.name
 with zipfile.ZipFile(d/'UX-Instinct-v2.11.2.zip') as w:w.extractall(d/'release')
 for py in ['audit.py','review.py']:subprocess.run([sys.executable,py],cwd=d,check=True)
 assert (root/'Review.html').read_bytes()==(d/'Review.html').read_bytes()
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for w in [390,1280]:assert len(test(b,w,(d/'Review.html').as_uri()))==1
  b.close()
print(len(items),z.stat().st_size,hashlib.sha256(z.read_bytes()).hexdigest())
