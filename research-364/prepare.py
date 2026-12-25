from pathlib import Path
import hashlib,zipfile
base=Path('../research-361')
src=next(base.glob('UX-*.zip'))
assert hashlib.sha256(src.read_bytes()).hexdigest()=='784806c3908d3287742829f3026839be99f28e4bb94184571b5efd39e2fba076'
with zipfile.ZipFile(src) as z:data={k:z.read(k) for k in z.namelist()}
for k in ['README.md','INSTALL.md']:data[k]=data[k].replace(b'2.17.91 candidate',b'2.17.92 candidate')
for k in ['package/route.py','ux-instinct/scripts/route.py']:
 s=data[k].decode()
 a=s.index('def angular_checks(')
 b=s.index('def _guidance',a)
 part=s[a:b]
 for before,after in [
 ('If using WebGL, match shared uniform precision across shaders. Draw after sizing. Check picking.', 'In WebGL match shared uniform precision. Size before drawing.'),
 ('Rotate only the picked part about its fixed pivot. Hit test visible geometry. Separate orbit from edits.', 'Pick visible geometry. Orbit separately. Rotate only selected part about its fixed pivot.'),
 ('Preserve grab offset. Map pointer rays to the rotation plane. Accumulate signed angle deltas, unwrap at zero, guard near-axis and edge-on rays.', 'Preserve grab offset. Intersect rays with rotation plane. Unwrap signed angle deltas. Guard near pivot. Edge-on, lock drag perpendicular to projected axle.'),
 ('Rebase the last pointer on resize. Test axial and oblique arcs. Keep neighbors still.', 'On resize reproject the grip and retain its pointer offset. Test axial and oblique arcs.'),
 ('Only owning pointer commits on release.', 'Only owner commits on release.'),
 ('Check postMessage source.', 'Check postMessage source. Avoid direct frame reads.'),
 ('When standalone prose and chat coexist, isolate native Undo in one titled srcdoc iframe per field per project.', 'For standalone prose and chat, isolate native Undo in one titled srcdoc iframe per field per project.')]:
  assert part.count(before)==1
  part=part.replace(before,after)
 data[k]=(s[:a]+part+s[b:]).encode()
data['test_pivot.py']=b"""import unittest
from package import route
class Pivot(unittest.TestCase):
 def test_singular(self):
  h=route.guidance('Build a 3D editor. Let visitors rotate the doors on their hinges and chat with a carpenter.',True)
  for term in ['perpendicular to projected axle','reproject the grip','Avoid direct frame reads','fixed pivot','Group repeats']:
   self.assertIn(term,h)
  self.assertNotIn('projected axle',route.guidance('Build a 3D viewer that only orbits around a product.',True))
 def test_options(self):
  for m in [set(),{'chat'},{'chat','outbox'}]:
   for flags in [[],['--thread'],['--files'],['--files','--thread']]:
    self.assertLessEqual(len(route.angular_checks(m,flags)),route.LIMIT)
"""
for name in ['integration.py','publishing.py','history.py','cases.py','exercise.py']:
 f=base/name
 Path(name).write_text(f.read_text(encoding='utf8').replace('361','364').replace('358','361'),encoding='utf8')
dest=Path('UX-Instinct-v2.17.92-candidate.zip')
with zipfile.ZipFile(dest,'w') as z:
 for k,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(k),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
print(hashlib.sha256(dest.read_bytes()).hexdigest())
from release.package import route
print(len(route.angular_checks({'chat','outbox'},['--files','--thread'])))
