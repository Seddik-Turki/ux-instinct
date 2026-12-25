from pathlib import Path
import zipfile,hashlib
base=Path('../research-380')
src=next(base.glob('UX-*.zip'))
assert hashlib.sha256(src.read_bytes()).hexdigest()=='014ace33fff17ce1ae105d9a77648106f9bf9dc610aa9b055a32e3f38c142a36'
with zipfile.ZipFile(src) as z:data={k:z.read(k) for k in z.namelist()}
for k in ['README.md','INSTALL.md']:data[k]=data[k].replace(b'2.17.95 candidate',b'2.17.96 candidate')
for k in ['package/route.py','ux-instinct/scripts/route.py']:
 assert data[k]==Path('../research-382/fix/route.py').read_bytes()
 data[k]=Path('candidate/route.py').read_bytes()
for name in ['integration.py','publishing.py','history.py']:
 f=base/name
 Path(name).write_text(f.read_text(encoding='utf8').replace('380','383').replace('375','380'),encoding='utf8')
data['test_scope.py']=b'''import unittest
from package import route
class Scope(unittest.TestCase):
 def test_local(self):
  for feature in ['read-only parts table','view-only drawings','noninteractive legend','automatic rotation of the camera']:
   q='Make a 3D workshop. Add a '+feature+'. Allow each flap to rotate about a pin.'
   self.assertIn('signed angle',route.guidance(q,True),feature)
 def test_veto(self):
  for phrase in ['Do not turn the arms.', 'A read-only model. Rotate the arms.', 'Show a noninteractive chart of how to turn the blades.', 'Only the motor can turn the arms.', 'Auto-rotate the camera.']:
   self.assertNotIn('signed angle',route.guidance('Build a 3D editor. '+phrase,True),phrase)
'''
dest=Path('UX-Instinct-v2.17.96-candidate.zip')
with zipfile.ZipFile(dest,'w') as z:
 for k,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(k),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
print(hashlib.sha256(dest.read_bytes()).hexdigest())
