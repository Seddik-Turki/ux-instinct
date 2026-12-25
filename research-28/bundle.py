"""Bundle review artifacts, excluding the archive, generated intermediates and local paths."""
from pathlib import Path
from zipfile import ZipFile,ZipInfo,ZIP_DEFLATED
import hashlib,re,json
p=Path(__file__).resolve().parent
items=['Start.html','Model-AB.html','Compare.html','README.md','revision/PLAN.md','revision/UX-Instinct-v2.8.1.zip','UX-Instinct-v2.8.zip','model-results.json','browser-results.json','orphan-results.json','drift.json','locators.json','probes.py','probes.json','initial.json','browser_test.py','pilot.py','revision/preflight.json','release/INSTALL.md','release/ux-instinct/references/reentry.md']
assert all(x in items for x in re.findall('href="([^"]+)"',(p/'Start.html').read_text(encoding='utf8')))
for folder,v in [(p,'2.8'),(p/'revision','2.8.1')]:
 z=folder/('UX-Instinct-v'+v+'.zip')
 assert hashlib.sha256(z.read_bytes()).hexdigest()==json.loads((folder/'manifest.json').read_text())['archive']
for name in list(items):
 if name.endswith('.md'):
  for link in re.findall(r'\]\(([^)]+)\)',(p/name).read_text(encoding='utf8')):
   if link.startswith(('https:','#')):continue
   target=(p/name).parent/link
   assert target.is_file() and target.resolve().is_relative_to(p)
   key=target.relative_to(p).as_posix()
   if key not in items:items.append(key)
archive=p/'UX-Instinct-review.zip'
with ZipFile(archive,'w') as z:
 for name in sorted(items):
  data=(p/name).read_bytes()
  assert b'C:\\Users\\' not in data
  z.writestr(ZipInfo(name),data,compress_type=ZIP_DEFLATED)
with ZipFile(archive) as z:
 assert z.testzip() is None
 for name in items:assert z.read(name)==(p/name).read_bytes()
print(len(items),archive.stat().st_size)
