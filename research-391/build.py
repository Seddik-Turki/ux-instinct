from pathlib import Path
import zipfile,hashlib
base=Path('../research-389')
archive=next(base.glob('UX-*.zip'))
assert hashlib.sha256(archive.read_bytes()).hexdigest()=='0734fab07379ad7c0ec4344441e51ce138a538a21eb0e47bb0671bcc8b3a4bd7'
with zipfile.ZipFile(archive) as z:data={k:z.read(k) for k in z.namelist()}
s=data['package/route.py'].decode()
a=s.index('def angular_checks(')
b=s.index(' return cue',a)
cue=s[a:b].replace('Prefix SVG IDs.', 'Prefix SVG IDs and JS helpers.').replace('Keep existing UI.', 'Keep UI.').replace('Match WebGL uniform precision.', 'Match uniform precision.')
assert len(cue)<=b-a
for k in ['package/route.py','ux-instinct/scripts/route.py']:
 assert data[k].decode()==s
 data[k]=(s[:a]+cue+s[b:]).encode()
Path('candidate/route.py').write_bytes(data['package/route.py'])
for k in ['README.md','INSTALL.md']:data[k]=data[k].replace(b'2.17.98 candidate',b'2.17.99 candidate')
data['test_draw_helpers.py']=b"""import unittest
from package import route
class Draw(unittest.TestCase):
 def test_prefix(self):
  h=route.guidance('Build a 3D exhibit. Tilt both panels by dragging their edges. Include a chat with a curator.',True)
  self.assertIn('Prefix SVG IDs and JS helpers',h)
  self.assertIn('uniform precision',h)
  self.assertNotIn('JS helpers',route.guidance('Build a standalone chat room.',True))
"""
dest=Path('UX-Instinct-v2.17.99-candidate.zip')
with zipfile.ZipFile(dest,'w') as z:
 for k,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(k),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
print(hashlib.sha256(dest.read_bytes()).hexdigest())
