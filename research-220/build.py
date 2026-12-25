from pathlib import Path
import zipfile,hashlib
src=next(Path('../research-217').glob('UX*.zip'))
assert hashlib.sha256(src.read_bytes()).hexdigest()=='8f693f1e8a3e191dc5070304f0198be1be64418a6d4a964e8be680bc131c1632'
with zipfile.ZipFile(src) as z:data={n:z.read(n) for n in z.namelist()}
def change(n,a,b):
 s=data[n].decode()
 assert s.count(a)==1,(n,a)
 data[n]=s.replace(a,b).encode()
for n in ['README.md','INSTALL.md']:change(n,'2.17.48 candidate','2.17.49 candidate')
a='move or hide collisions and keep them off objects.'
for n in ['package/route.py','ux-instinct/scripts/route.py','test_spatial.py','test_named_layout.py']:
 change(n,a,a+' Check overlay text contrast over light and dark views.')
change('ux-instinct/references/continuity.md','## Interactive scenes','''## Interactive scenes

Orbit and zoom until the lightest and darkest parts of the scene pass under any fixed instructions, dimensions or camera labels. Check the initial view and presets separately. Compare the foreground with what actually appears behind each line. Try moving the text to a stable area in the existing design or adjusting its existing backing. Preserve the layout and avoid adding a new panel just for this check.''')
data['test_backdrop.py']=('''import unittest
from package import route
class Backdrop(unittest.TestCase):
 def test_orbit(self):
  for q in '''+repr([Path(f'../research-{n}/brief.txt').read_text() for n in [213,218,219,212]])+''':
   h=route.guidance(q,True)
   self.assertEqual('light and dark views' in h,'3D' in q)
   self.assertLessEqual(len(h),1450)
  self.assertNotIn("light and dark views",route.guidance("Make a bakery menu.",True))
''').encode()
dest='UX-Instinct-v2.17.49-candidate.zip'
with zipfile.ZipFile(dest,'w') as z:
 for n,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(n),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
