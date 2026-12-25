from pathlib import Path
import hashlib,zipfile
from cases import cases,base,tail
from holdout import checks
archive=next(Path('../research-411').glob('UX-*.zip'))
assert hashlib.sha256(archive.read_bytes()).hexdigest()=='492255ffb2278ea8c6fd3b8a91295bf7074bcdd767e54f286958d23d699036ce'
with zipfile.ZipFile(archive) as z:data={k:z.read(k) for k in z.namelist()}
for k in ['package/route.py','ux-instinct/scripts/route.py']:
 assert data[k]==Path('../research-414/fix/route.py').read_bytes()
 data[k]=Path('candidate/route.py').read_bytes()
for k in ['README.md','INSTALL.md']:data[k]=data[k].replace(b'2.18.6 candidate',b'2.18.7 candidate')
data['test_pose_history.py']=("""import unittest
from package import route
class MixedHistory(unittest.TestCase):
 def test_angle_history(self):
  for prompt, expected in """+repr(cases+[(base+t+tail,e) for e,t in checks])+""":
   with self.subTest(q=prompt):
    s=route.guidance(prompt,True)
    self.assertEqual('Restore text editions' in s,expected)
    self.assertLessEqual(len(s),route.LIMIT)
    if expected:
     for token in ('Arrow keys','Archive edits','Keep pose and chat','Send once','Escape'):self.assertIn(token,s)
""").encode()
dest=Path('UX-Instinct-v2.18.7-candidate.zip')
with zipfile.ZipFile(dest,'w') as z:
 for k,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(k),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
print(hashlib.sha256(dest.read_bytes()).hexdigest())
