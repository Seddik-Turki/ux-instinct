from inflection import *
import zipfile,hashlib
archive=next(Path('../research-418').glob('UX-*.zip'))
assert hashlib.sha256(archive.read_bytes()).hexdigest()=='643cdbd5e79ef07975c43b6507260fa112c1b75844ec9cce8ec765c8b9e16195'
with zipfile.ZipFile(archive) as z:data={k:z.read(k) for k in z.namelist()}
for k in ['package/route.py','ux-instinct/scripts/route.py']:
 assert data[k]==src.read_bytes()
 data[k]=Path('candidate/route.py').read_bytes()
for k in ['README.md','INSTALL.md']:data[k]=data[k].replace(b'2.18.9 candidate',b'2.18.10 candidate')
data['test_restore_verbs.py']=("""import unittest
from package import route
class RestoreVerbs(unittest.TestCase):
 def test_verbs(self):
  for q,want in """+repr(examples())+""":
   with self.subTest(q=q):
    s=route.guidance(q,True)
    self.assertEqual('Restore text editions' in s,want)
    self.assertLessEqual(len(s),route.LIMIT)
    if want:
     for word in ['Keep focus','Arrow keys','immediate Ctrl+Shift+Z','Send once']:self.assertIn(word,s)
""").encode()
dest=Path('UX-Instinct-v2.18.10-candidate.zip')
with zipfile.ZipFile(dest,'w') as z:
 for k,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(k),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
print(hashlib.sha256(dest.read_bytes()).hexdigest())
