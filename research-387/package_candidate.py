from pathlib import Path
import zipfile,hashlib
base=Path('../research-383')
src=next(base.glob('UX-*.zip'))
assert hashlib.sha256(src.read_bytes()).hexdigest()=='bf30505c35eb71227adfed9c27c9f8236f4d8e65433ee7dd9e9cba8d5b7369d1'
with zipfile.ZipFile(src) as z:data={k:z.read(k) for k in z.namelist()}
for k in ['README.md','INSTALL.md']:data[k]=data[k].replace(b'2.17.96 candidate',b'2.17.97 candidate')
for k in ['package/route.py','ux-instinct/scripts/route.py']:
 old=data[k].decode()
 i=old.index('def angular_checks(')
 j=old.index(' return cue',i)
 s=old[i:j]
 for a,b in [
 ('Group repeats. Ctrl/Cmd+Z and Shift redo only with scene focus.', 'Group repeats to keyup despite slider changes. Separate taps. Ctrl/Cmd+Z, Shift redo: focused scene or angle slider.'),
 ('Check startup and narrow layouts.', 'Check startup, phone fit.'),
 ('Use distinct names for storage and projection.', 'Use distinct names for storage and projection.'),
 ('Turn selection about its fixed pivot.', 'Turn on fixed pivot.'),
 ('Intersect rays with rotation plane.', 'Raycast turn plane.'),
 ('Only owner commits on release.', 'Owner alone commits on up.'),
 ('Test single-line Enter and Send separately on unchanged restored drafts.', 'Test single-line Enter and Send separately on unchanged restored drafts.'),
 ('Keep competing drafts. Never revive superseded drafts.', 'Keep competing drafts. Never revive superseded drafts.'),
 ('Keep grab offset.', 'Keep grab offset.'),
 ('On resize reproject the grip with pointer offset.', 'Resize: reproject the grip with offset.')]:
  assert a in s
  s=s.replace(a,b)
 print(len(s)-len(old[i:j]))
 data[k]=(old[:i]+s+old[j:]).encode()
data['test_angle_history.py']=b"""import unittest
from package import route
class AngleHistory(unittest.TestCase):
 def test_scope(self):
  q='Build a 3D workshop. Let users turn each vane about its shaft.'
  h=route.guidance(q,True)
  for term in ['to keyup despite slider changes','Separate taps','focused scene or angle slider','Ignore typing and IME']:self.assertIn(term,h)
  self.assertNotIn('angle slider',route.guidance('Build a chat app with a volume slider.',True))
 def test_budget(self):
  self.assertLessEqual(len(route.angular_checks({'chat','outbox'},['--thread','--files'])),1450)
"""
dest=Path('UX-Instinct-v2.17.97-candidate.zip')
with zipfile.ZipFile(dest,'w') as z:
 for k,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(k),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
print(hashlib.sha256(dest.read_bytes()).hexdigest())
