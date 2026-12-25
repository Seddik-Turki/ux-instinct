from pathlib import Path
import hashlib,zipfile
base=Path('../research-364')
src=next(base.glob('UX-*.zip'))
assert hashlib.sha256(src.read_bytes()).hexdigest()=='2aa5efd8369d66ad335b2f4e48b2e6761ef774f55adaecfd2af9ea6ec5ee9935'
with zipfile.ZipFile(src) as z:data={k:z.read(k) for k in z.namelist()}
for k in ['README.md','INSTALL.md']:data[k]=data[k].replace(b'2.17.92 candidate',b'2.17.93 candidate')
for k in ['package/route.py','ux-instinct/scripts/route.py']:
 a=b'Unwrap signed angle deltas.'
 assert data[k].count(a)==1
 data[k]=data[k].replace(a,b'Unwrap signed angle deltas. At stops clamp pose, keep raw drag total.')
data['test_stops.py']=b"""import unittest
from package import route
class Stops(unittest.TestCase):
 def test_stop(self):
  q='Build a 3D design editor. Set each wing angle by dragging it and chat with a technician. Include offline sending, threaded replies and attachments.'
  hint=route.guidance(q,True)
  self.assertIn('keep raw drag total',hint)
  self.assertIn('projected axle',hint)
  self.assertIn('remote Send',hint)
  self.assertLessEqual(len(hint),route.LIMIT)
  self.assertNotIn('raw drag total',route.guidance('Create a chat room with scheduled delivery and a stop button.',True))
"""
for name in ['integration.py','publishing.py','history.py']:
 f=base/name
 Path(name).write_text(f.read_text(encoding='utf8').replace('364','368').replace('361','364'),encoding='utf8')
dest=Path('UX-Instinct-v2.17.93-candidate.zip')
with zipfile.ZipFile(dest,'w') as z:
 for k,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(k),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
print(hashlib.sha256(dest.read_bytes()).hexdigest())
from release.package import route
print(len(route.angular_checks({'chat','outbox'},['--files','--thread'])))
