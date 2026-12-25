from pathlib import Path
import hashlib,zipfile
archive=next(Path('../research-391').glob('UX-*.zip'))
assert hashlib.sha256(archive.read_bytes()).hexdigest()=='807d00b9d6c1e025c56a517c85ad1bf0c80477f77709d409eeffdba9c6460559'
with zipfile.ZipFile(archive) as z:data={k:z.read(k) for k in z.namelist()}
for k in ['package/route.py','ux-instinct/scripts/route.py']:
 assert data[k]==Path('../research-392/fix/route.py').read_bytes()
 data[k]=Path('candidate/route.py').read_bytes()
for k in ['README.md','INSTALL.md']:data[k]=data[k].replace(b'2.17.99 candidate',b'2.18.4 candidate')
data['test_constrained.py']= """import unittest
from package import route
class Constraints(unittest.TestCase):
 def test_repeated_send(self):
  q='Build a newsroom with an editable introduction, an editable script and team chat per story. Use localStorage. Return standalone HTML.'
  s=route.guidance(q,True)
  self.assertIn('shared draft revision ID',s)
  self.assertIn('Never group textareas',s)
  self.assertLessEqual(len(s),route.LIMIT)
 def test_quoted(self):
  for operation,expected in [('A comment reads “Drag the handle around the hinge”.',False),('Label “Set the joint angle”. Rotate the arm around the pin.',True),('Drag the handle around its pivot while the camera remains fixed.',True)]:
   self.assertEqual('signed angle' in route.guidance('Build a 3D inspector. '+operation,True),expected)
 def test_context(self):
  for action,expected in [('Set the fold angle of a paper map.',True),('Drag the lid to change how far it swings. Travel is 80 degrees.',True),('Drag the viewpoint around a hinge.',False),('An illustration of someone pulling the handle around a pivot.',False),('The user is forbidden to drag the lid around its hinge.',False),('Drag the bag to open it. Its decal is rotated 20 degrees.',False)]:
   with self.subTest(action=action):
    self.assertEqual('signed angle' in route.guidance('Make a 3D editor. '+action,True),expected)
 def test_motion(self):
  for action in ['Drag the cover open on the spine.', 'Set the tilt angle.', 'The clamp swings through 120 degrees. Pull it open.']:
   self.assertIn('signed angle',route.guidance('Make a 3D editor. '+action,True))
 def test_static(self):
  for action in ['Orbit the model through 60 degrees.', 'Drag a bolt along the axis to slide it out.', 'Show a caption reading "Set the tilt angle".', 'Set the tilt angle of the camera.']:
   self.assertNotIn('signed angle',route.guidance('Make a 3D editor. '+action,True))
""".encode("utf8")
dest=Path('UX-Instinct-v2.18.4-candidate.zip')
with zipfile.ZipFile(dest,'w') as z:
 for k,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(k),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
print(hashlib.sha256(dest.read_bytes()).hexdigest())





