from pathlib import Path
import hashlib,zipfile
src=next(Path('../research-387').glob('UX-*.zip'))
assert hashlib.sha256(src.read_bytes()).hexdigest()=='882edbd66b2cf1d0682b7805979b39918917486e8c5e8e3bf3299923f3c9fe84'
with zipfile.ZipFile(src) as z:data={k:z.read(k) for k in z.namelist()}
for k in ['README.md','INSTALL.md']:data[k]=data[k].replace(b'2.17.97 candidate',b'2.17.98 candidate')
for k in ['package/route.py','ux-instinct/scripts/route.py']:data[k]=Path('candidate/route.py').read_bytes()
data['test_tilt.py']=b"""import unittest
from package import route
class Tilt(unittest.TestCase):
 def test_manual(self):
  for task in ['Tilt each panel by dragging its front edge','Drag a shutter by its bottom edge to tilt it','Tilt a roof vent on its rear hinge']:
   h=route.guidance('Build a 3D configurator. '+task+'. Include a conversation with a technician.',True)
   for phrase in ['fixed pivot','slider changes','remote Send']:self.assertIn(phrase,h)
 def test_exclusions(self):
  for task in ['Tilt the camera by dragging its front edge','Never tilt the panel by dragging its edge','Show a video of users tilting each panel by dragging its edge','Only the motor can tilt the vent on its rear hinge']:
   self.assertNotIn('signed angle',route.guidance('Build a 3D configurator. '+task,True))
"""
dest=Path('UX-Instinct-v2.17.98-candidate.zip')
with zipfile.ZipFile(dest,'w') as z:
 for k,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(k),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
print(hashlib.sha256(dest.read_bytes()).hexdigest())
