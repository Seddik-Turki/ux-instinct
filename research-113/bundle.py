from study import *
assert read(root/'freeze.json')==json.loads(json.dumps(sign()))
with zipfile.ZipFile(archive) as z:data={n:z.read(n) for n in z.namelist()}
for sub in ['package','ux-instinct/scripts']:
 data[sub+'/route.py']=(root/'fix/route.py').read_bytes()
for doc in ['README.md','INSTALL.md']:
 data[doc]=data[doc].replace(b'2.17.14 candidate',b'2.17.15 candidate').replace(b'## Keyboard placement in 3D',b'''## Scene typography

Check text at narrow phone, split-pane and desktop widths. Use the rendered font to measure canvas labels. Keep the main view clear. Reposition labels when the camera changes, and suppress nonessential annotations before they obscure each other. Keep the object list readable and accessible.

## Keyboard placement in 3D''')
h=get(root/'revised.txt').strip()
old=get(root.parent/'research-112/revised.txt').strip()
assert repr(old).encode() in data['test_spatial.py']
data['test_spatial.py']=data['test_spatial.py'].replace(repr(old).encode(),repr(h).encode())
data['test_scene_type.py']=('''import unittest
from package import route
class SceneType(unittest.TestCase):
 def test_labels(self):
  q='''+repr(prompt('stage1'))+'''
  text=route.guidance(q,True)
  for part in ['split pane','tight tracking','Measure canvas labels','overlapping text','Arrow keys','capture loss']:
   self.assertIn(part,text)
  self.assertLessEqual(len(text),1450)
  self.assertNotIn('Measure canvas labels',route.guidance('Make a pricing table for three subscription plans.',True))
''').encode()
data['test_inline_scene.py']=data['test_inline_scene.py'].replace(b'phone and desktop',b'phone, split pane and desktop')
dest='UX-Instinct-v2.17.15-candidate.zip'
with zipfile.ZipFile(dest,'w') as z:
 for n,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(n),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
for sub in ['package','ux-instinct/scripts']:
 for q,expected in [(prompt('stage1'),h),(get(root.parent/'research-108/brief.txt').strip(),get(root.parent/'research-108/proposed.txt').strip())]:
  assert subprocess.check_output([sys.executable,'-X','utf8','release/'+sub+'/route.py','inline'],input=q,encoding='utf8').strip()==expected

