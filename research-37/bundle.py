from verify import *
from pathlib import Path
import zipfile,tempfile,subprocess
old=root.parent/'research-36'
items=[root/f for f in 'README.md Review.html review.py review.template.html verify.py UX-Instinct-v2.12.2.zip audit.py briefs.json pilot.py manifest.json freeze.json gallery.py harness.html lab.py extra.py real.py hidpi.py density.py precision.py isolate.py viewer.py escapement.py compare.py comparison.csv drift.py bundle.py'.split()]
items+=list(root.glob('*.json'))
items+=[root.parent/'research-33/metrics.py',old/'isolate.json']
for app,prev,draft in [('escapement',old,'astra')]:
 for d in [root,prev]:
  for arm in ['-'+draft+'-draft','-'+('sol' if app=='escapement' else 'astra')+'-skill']:
   for suffix in ['.html','.json','390.png','1280.png']:
    f=d/'pilot'/(app+arm+suffix)
    assert f.exists()
    items.append(f)
  items+=list(d.glob(app+'-*-skill-*.json'))
items=sorted(set(items))
z=root/'UX-Instinct-Round-37.zip'
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED) as w:
 for p in items:
  if p.suffix!='.png':assert b'c:\\users\\' not in p.read_bytes().lower(),p.name
  w.write(p,p.relative_to(root.parent))
with tempfile.TemporaryDirectory() as td:
 with zipfile.ZipFile(z) as w:
  assert not w.testzip()
  w.extractall(td)
 d=Path(td)/root.name
 with zipfile.ZipFile(d/'UX-Instinct-v2.12.2.zip') as w:w.extractall(d/'release')
 for py in ['audit.py','review.py','compare.py']:subprocess.run([sys.executable,py],cwd=d,check=True)
 assert (root/'Review.html').read_bytes()==(d/'Review.html').read_bytes()
 assert (root/'comparison.csv').read_bytes()==(d/'comparison.csv').read_bytes()
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for w in [390,1280]:assert len(test(b,w,(d/'Review.html').as_uri()))==1
  b.close()
print(len(items),z.stat().st_size,hashlib.sha256(z.read_bytes()).hexdigest())


