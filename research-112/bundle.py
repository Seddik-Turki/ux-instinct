from study import *
assert read(root/'freeze.json')==json.loads(json.dumps(sign()))
with zipfile.ZipFile(archive) as z:data={n:z.read(n) for n in z.namelist()}
for sub in ['package','ux-instinct/scripts']:
 data[sub+'/route.py']=(root/'fix/route.py').read_bytes()
for doc in ['README.md','INSTALL.md']:
 data[doc]=data[doc].replace(b'2.17.13 candidate',b'2.17.14 candidate').replace(b'## Writing workflows',b'''## Keyboard placement in 3D

When a scene already lists movable objects, make the names keyboard reachable. Keep focus on the selected object as arrow keys move it in the displayed view. Record keyboard moves in undo history. Leave text editing and native inputs alone. Reserve grab cursors for actual targets.

## Writing workflows''')
h=get(root/'revised.txt').strip()
old=get(root.parent/'research-98/revised.txt').strip()
assert repr(old).encode() in data['test_spatial.py']
data['test_spatial.py']=data['test_spatial.py'].replace(repr(old).encode(),repr(h).encode())
data['test_nudge.py']=("""import unittest
from package import route
q="""+repr(prompt('stage1'))+"""
class Placement(unittest.TestCase):
 def test_movement(self):
  x=route.guidance(q,True)
  for term in ['focusable buttons','Arrow keys','pointer','grab only','capture loss','undo','native inputs']:
   self.assertIn(term,x)
 def test_scope(self):
  for text in ['Build a product list.',q.replace('list','legend'),q+' No keyboard controls.',q+' Use a read-only list.']:
   self.assertNotIn('Arrow keys nudge',route.guidance(text,True))
""").encode()
dest='UX-Instinct-v2.17.14-candidate.zip'
with zipfile.ZipFile(dest,'w') as z:
 for n,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(n),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
for sub in ['package','ux-instinct/scripts']:
 for q,expected in [(prompt('stage1'),h),(get(root.parent/'research-108/brief.txt').strip(),get(root.parent/'research-108/proposed.txt').strip())]:
  assert subprocess.check_output([sys.executable,'-X','utf8','release/'+sub+'/route.py','inline'],input=q,encoding='utf8').strip()==expected
