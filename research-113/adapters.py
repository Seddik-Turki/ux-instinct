from pathlib import Path
old=Path('../research-112')
def read(n):return (old/n).read_text(encoding='utf8')
def put(f,s):Path(f).write_text(s,encoding='utf8')
s=read('navigation.py').replace("(out if arm=='nudge' else earlier)","out")
put('navigation.py',s)
s=read('bundle.py')
s=s[:s.index('for doc in')]+"""for doc in ['README.md','INSTALL.md']:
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
"""+s[s.index("dest='UX-Instinct"):].replace('2.17.14','2.17.15')
put('bundle.py',s)
for file in ['capture.py','release.py']:
 s=Path('../research-'+('109' if file=='capture.py' else '103'),file).read_text(encoding='utf8')
 s='from probe import *\n'+s.split('from probe import *\n')[1]
 s=s.replace('if dest.exists():continue',"if dest.exists() or not f.with_suffix('.1280').exists():continue")
 put(file,s)
for n in ['integration.py','coverage.py']:
 put(n,read(n).replace('[110,112]','[112,113]'))
for n in ['compare.py','qa.py','ballot_test.py']:
 s=Path('../research-98',n).read_text(encoding='utf8')
 if n=='compare.py':
  s=s.replace("get(root/('revised.txt' if arm=='revised' else 'proposed.txt')).strip()","get(root/'revised.txt').strip()").replace("98-","113-").replace("Round 98","Round 113").replace("round98-","round113-")
  s=s.replace('Drag the blue drum kit and release.', 'Select Drum kit in the list and press Right. Try Tab from the show name and move the kit with the arrows. In top view, does Up move it up? Check text spacing in Both and Solo. Then drag the blue drum kit and release.')
  s=s[:s.index('for group in')]+"build('Review','control','nudge')\n"
 else:
  s=s.replace('98/','113/').replace("['Review','Revision','Frozen']","['Review']")
 put(n,s)
