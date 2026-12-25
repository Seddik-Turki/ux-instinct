from cases import *
import zipfile,hashlib
archive=next(Path('../research-187').glob('UX*.zip'))
assert hashlib.sha256(archive.read_bytes()).hexdigest()=='562be213f4637d1c4833d3f4f1443c0fbbae466994d54ef48c8d65fd0883ad3b'
with zipfile.ZipFile(archive) as z:data={n:z.read(n) for n in z.namelist()}
s=data['package/route.py'].decode()
where='  # Require an edited essay'
assert s.count(where)==1
s=s.replace(where,Path('insert.txt').read_text().rstrip()+'\n'+where)
anchor="   if requested(r'outbox(?!"
assert s.count(anchor)==1
s=s.replace(anchor,Path('offline.txt').read_text().rstrip()+'\n'+anchor)
for n in ['package/route.py','ux-instinct/scripts/route.py']:data[n]=s.encode()
for n in ['README.md','INSTALL.md']:data[n]=data[n].replace(b'2.17.39 candidate',b'2.17.40 candidate')
data['test_translation.py']=('''import unittest
from package import route
class Translation(unittest.TestCase):
 def test_destinations(self):
  for q,expected in '''+repr(list(cases()))+''':
   with self.subTest(q=q):
    text=route.guidance(q,True)
    self.assertEqual('For prose and chat' in text,expected)
    self.assertLessEqual(len(text),1450)
''').encode()
from connect import network
data['test_connectivity.py']=('''import unittest
from package import route
class Connectivity(unittest.TestCase):
 def test_offline(self):
  for q,expected in '''+repr(list(network()))+''':
   with self.subTest(q=q):
    self.assertEqual('outbox' in route.plan(q)[0],expected)
    self.assertLessEqual(len(route.guidance(q,True)),1450)
''').encode()
dest='UX-Instinct-v2.17.40-candidate.zip'
with zipfile.ZipFile(dest,'w') as z:
 for n,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(n),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
r=load(194)
hint=r.guidance(next(cases())[0],True)
Path('revised.txt').write_text(hint)
print(len(hint))
