from verify import *
from report_check import test_report
from pathlib import Path
import zipfile,tempfile,subprocess
files='README.md Review.html Soundcheck.html Results.html review.py review.template.html report.py report.template.html report_check.py metrics.py matrix.csv verify.py UX-Instinct-v2.11.2.zip audit.py briefs.json protocol.md pilot.py manifest.json freeze.json gallery.py harness.html lab.py extra.py real.py soundcheck.py errata.py roster.py viewer.py escapement.py drift.py bundle.py'.split()
items={root/f for f in files}
items.update(root.glob('*.json'))
for ext in ('*.png','*.html','*.json'):items.update(out.glob(ext))
z=root/'UX-Instinct-Round-33.zip'
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED) as w:
 for p in sorted(items):
  if p.suffix!='.png':assert b'c:\\users\\' not in p.read_bytes().lower(),p.name
  w.write(p,p.relative_to(root))
with tempfile.TemporaryDirectory() as td:
 with zipfile.ZipFile(z) as w:
  assert not w.testzip()
  w.extractall(td)
 d=Path(td)
 with zipfile.ZipFile(d/'UX-Instinct-v2.11.2.zip') as w:w.extractall(d/'release')
 for py in ['audit.py','review.py','report.py']:subprocess.run([sys.executable,py],cwd=d,check=True)
 audit=json.loads((d/'audit.json').read_text())
 assert len(audit)==8 and all(r['complete_script'] for r in audit)
 for name in ['Review.html','Results.html','matrix.csv']:assert (root/name).read_bytes()==(d/name).read_bytes()
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for w in [390,1280]:
   assert len(test(b,w,(d/'Review.html').as_uri()))==4
   assert test_report(b,d,w)==4
   assert len(test(b,w,(d/'Soundcheck.html').as_uri()))==1
   print('checked',w,flush=True)
  b.close()
print(len(items),z.stat().st_size,hashlib.sha256(z.read_bytes()).hexdigest())
