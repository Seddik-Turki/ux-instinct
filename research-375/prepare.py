from pathlib import Path
import hashlib,zipfile
base=Path('../research-368')
src=next(base.glob('UX-*.zip'))
assert hashlib.sha256(src.read_bytes()).hexdigest()=='361e5d749d42a132eeaa2050b10aa4ccc2eac7a097cb1bdb5ed6dfa88dc219c9'
with zipfile.ZipFile(src) as z:data={k:z.read(k) for k in z.namelist()}
for k in ['README.md','INSTALL.md']:data[k]=data[k].replace(b'2.17.93 candidate',b'2.17.94 candidate')
for k in ['package/route.py','ux-instinct/scripts/route.py']:
 for old,new in [
  ('Check narrow layouts. In WebGL match shared uniform precision.', 'Check startup and narrow layouts. Match WebGL uniform precision.'),
  ('Test Enter and Send separately in single-line chat. Respect multiline and IME.', 'Test single-line Enter and Send separately on unchanged restored drafts. Respect multiline and IME.'),
  ('Retire sent history even on remote Send. Preserve later edits.', 'Retire sent history even on remote Send. Keep later edits.'),
  ('On resize reproject the grip and retain its pointer offset.', 'On resize reproject the grip and keep pointer offset.'),
  ('Rotate only selected part about its fixed pivot.', 'Rotate only selection about its fixed pivot.')]:
  assert data[k].count(old.encode())==1
  data[k]=data[k].replace(old.encode(),new.encode())
data['test_restored.py']=b'''import unittest
from package import route
class Restore(unittest.TestCase):
 def test_reload(self):
  q='Build a 3D design editor. Set each wing angle by dragging it and chat with a technician. Include offline sending, threaded replies and attachments.'
  cue=route.guidance(q,True)
  self.assertIn('unchanged restored drafts',cue)
  self.assertIn('Check startup',cue)
  self.assertNotIn('restored drafts',route.guidance(q.split(' and chat')[0],True))
  self.assertLessEqual(len(route.angular_checks({'chat','outbox'},['--files','--thread'])),route.LIMIT)
'''
for name in ['integration.py','publishing.py','history.py']:
 f=base/name
 Path(name).write_text(f.read_text(encoding='utf8').replace('368','375').replace('364','368'),encoding='utf8')
dest=Path('UX-Instinct-v2.17.94-candidate.zip')
with zipfile.ZipFile(dest,'w') as z:
 for k,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(k),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
print(hashlib.sha256(dest.read_bytes()).hexdigest())
from release.package import route
print(len(route.angular_checks({'chat','outbox'},['--files','--thread'])))
