from study import *
assert read(root/'freeze.json')==json.loads(json.dumps(sign()))
with zipfile.ZipFile(archive) as z:
 data={n:z.read(n) for n in z.namelist()}
for sub in ['package','ux-instinct/scripts']:
 assert data[sub+'/library.json']==Path('candidate/library.json').read_bytes()
 data[sub+'/route.py']=Path('candidate/route.py').read_bytes()
for doc in ['README.md','INSTALL.md']:
 data[doc]=data[doc].replace(b'2.17.0 preview',b'2.17.1 candidate').replace(b'## Optional shorter guidance',b'''## 3D guidance candidate

With --inline, the existing 3D manipulation and media route now covers pointer ownership, Ctrl/Cmd+Z and redo, text input focus and keeping the model clear of text. This is an experimental reminder tested on a shelving configurator. Review at narrow and wide widths. The default detailed path is unchanged.

## Optional shorter guidance''')
data['test_inline_scene.py']=b'''import unittest
from package import route
class Scene(unittest.TestCase):
 def test_mouse_and_keyboard(self):
  q="Build a 3D room planner. Drag furniture across the floor."
  h=route.guidance(q,True)
  for phrase in ["grabbing pointer","Ctrl/Cmd+Z","Shift+Ctrl/Cmd+Z","outside text inputs","phone and desktop","preserve","Separate"]:
   if phrase=="preserve":phrase="keep redo"
   if phrase=="Separate":phrase="camera separate"
   self.assertIn(phrase,h)
  self.assertIn("checks ",route.guidance(q))
  self.assertNotIn("checks ",h)
 def test_other_topics(self):
  self.assertNotIn("grabbing pointer",route.guidance("Create a chat app with messages queued until the connection returns.",True))
'''
data['test_inline_scene.py']=data['test_inline_scene.py'].replace(b'"preserve","Separate"',b'"keep redo","camera separate"').replace(b'   if phrase=="preserve":phrase="keep redo"\n   if phrase=="Separate":phrase="camera separate"\n',b'')
dest='UX-Instinct-v2.17.1-candidate.zip'
with zipfile.ZipFile(dest,'w') as z:
 for n,content in sorted(data.items()):z.writestr(zipfile.ZipInfo(n),content,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
for sub in ['package','ux-instinct/scripts']:
 assert subprocess.check_output([sys.executable,'-X','utf8','release/'+sub+'/route.py','inline'],input=prompt('rack1'),encoding='utf8').strip()==get(root/'proposed.txt').strip()

