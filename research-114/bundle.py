from study import *
assert read(root/'freeze.json')==json.loads(json.dumps(sign()))
with zipfile.ZipFile(archive) as z:data={n:z.read(n) for n in z.namelist()}
for sub in ['package','ux-instinct/scripts']:
 data[sub+'/route.py']=(root/'fix/route.py').read_bytes()
for doc in ['README.md','INSTALL.md']:
 data[doc]=data[doc].replace(b'2.17.15 candidate',b'2.17.16 candidate').replace(b'## Scene typography',b'''## Named layouts

An editable title on a 3D planner should keep keyboard placement available. While typing the title, arrow keys and text undo belong to the text field.

## Scene typography''')
h=get(root/'revised.txt').strip()
data['test_named_layout.py']=('''import unittest
from package import route
class NamedLayout(unittest.TestCase):
 def test_named(self):
  q='''+repr(prompt('stage1'))+'''
  self.assertEqual(route.guidance(q,True),'''+repr(h)+''')
  self.assertNotIn('Arrow keys',route.guidance(q+' Mouse only.',True))
  self.assertNotIn('Arrow keys',route.guidance('Edit the layout name in a settings panel.',True))
''').encode()
dest='UX-Instinct-v2.17.16-candidate.zip'
with zipfile.ZipFile(dest,'w') as z:
 for n,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(n),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
for sub in ['package','ux-instinct/scripts']:
 for q,expected in [(prompt('stage1'),h),(get(root.parent/'research-108/brief.txt').strip(),get(root.parent/'research-108/proposed.txt').strip())]:
  assert subprocess.check_output([sys.executable,'-X','utf8','release/'+sub+'/route.py','inline'],input=q,encoding='utf8').strip()==expected

