from make import *
import subprocess,tempfile,sys
assert sha(files['package/route.py'])=='7d28755748e1b765190cc9de7b344d6ecd4d66bb25fa2dbb9b639616e229bc96'
for k in ('README.md','INSTALL.md'):
 s=files[k].decode().replace('2.14.0 preview','2.14.1 routing experiment')
 s+="""
## Testing similar requests

This experimental router also checks incomplete answers, changes to the orientation of scene objects, and searches across chat channels. These examples exercise the boundaries of the English router.

- Orbiting the camera around fixed objects should not add object editing.
- A dashboard reporting how many visitors abandoned a form should not get advice to save drafts.
- Finding rooms by name is different from locating a message within them.

The experiment retains the previous design guidance and behavior cards. Round 58 generated the apps using the earlier 2.14.0 preview. This archive has only been evaluated for routing, installation and command behavior.
"""
 files[k]=s.encode()
cases=json.loads(get('paired.json'))
files['test_pairs.py']=('''import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent/'package'))
import route
class NearbyRequests(unittest.TestCase):
 def test_boundaries(self):
  for key,q in '''+repr(cases)+''':
   with self.subTest(key=key,prompt=q):
    ids,body=route.select(q)
    self.assertEqual(key.lstrip('!') in ids,not key.startswith('!'))
    self.assertLessEqual(len(ids),4)
    self.assertLessEqual(len(body),1450)
''').encode()
with zipfile.ZipFile(archive) as z:
 assert all(b==z.read(k) for k,b in files.items() if k not in ['README.md','INSTALL.md','package/route.py','ux-instinct/scripts/route.py','test_pairs.py'])
dest=root/'UX-Instinct-v2.14.1-experiment.zip'
with zipfile.ZipFile(dest,'w') as z:
 for k,v in sorted(files.items()):
  (root/'release'/k).write_bytes(v)
  z.writestr(zipfile.ZipInfo(k),v,compress_type=zipfile.ZIP_DEFLATED)
with tempfile.TemporaryDirectory() as tmp:
 with zipfile.ZipFile(dest) as z:
  assert z.testzip() is None
  z.extractall(tmp)
 for cwd,args in [(tmp,['-m','unittest','discover']),(root,['coverage.py']),(root,['integration.py',str(dest)])]:
  subprocess.run([sys.executable,'-X','utf8',*args],cwd=cwd,check=True)
(root/'manifest.json').write_text(json.dumps(dict(archive=sha(dest.read_bytes()),files={k:sha(v) for k,v in files.items()}),indent=2))
print(dest.name,dest.stat().st_size,sha(dest.read_bytes()))
