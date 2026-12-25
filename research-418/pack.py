from pathlib import Path
import hashlib,zipfile
from stress import brief,extras
archive=next(Path('../research-415').glob('UX-*.zip'))
assert hashlib.sha256(archive.read_bytes()).hexdigest()=='76cc1abf701f4ceef570e2950281f959dcd87c4d6f583b375100f65978c5d700'
with zipfile.ZipFile(archive) as z:data={k:z.read(k) for k in z.namelist()}
for k in ['package/route.py','ux-instinct/scripts/route.py']:
 assert data[k]==Path('../research-415/candidate/route.py').read_bytes()
 data[k]=Path('candidate/route.py').read_bytes()
for k in ['README.md','INSTALL.md']:data[k]=data[k].replace(b'2.18.7 candidate',b'2.18.9 candidate')
data['test_pose_budget.py']=('''import unittest
from package import route
class Budget(unittest.TestCase):
 def test_combined(self):
  brief, extras = '''+repr((brief,extras))+'''
  for bits in range(8):
   q=brief.replace('Invent',' '.join(t for i,t in enumerate(extras) if bits & 1<<i)+' Invent')
   s=route.guidance(q,True)
   self.assertLessEqual(len(s),route.LIMIT)
   for token in ['Restore text editions','Arrow keys','Escape','Send once','split','BOTH','local typing','Keep focus','immediate Ctrl+Shift+Z']+[t for i,t in enumerate(['durable','reply IDs','file picker']) if bits & 1<<i]:self.assertIn(token,s)
''').encode()
dest=Path('UX-Instinct-v2.18.9-candidate.zip')
with zipfile.ZipFile(dest,'w') as z:
 for k,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(k),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
print(hashlib.sha256(dest.read_bytes()).hexdigest())

