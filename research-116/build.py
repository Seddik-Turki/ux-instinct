from pathlib import Path
import zipfile,sys,json
with zipfile.ZipFile(next(Path('../research-115').glob('UX*.zip'))) as z:data={n:z.read(n) for n in z.namelist()}
old=b'Keep focus, bounds and undo. Leave native inputs alone.'
new=b'Keep focus, bounds and undo. Group repeated keydowns until keyup as one undo step. End the group on blur or focus change. Separate taps undo separately. Leave native inputs alone.'
for n in ['package/route.py','ux-instinct/scripts/route.py','test_named_layout.py','test_spatial.py']:
 assert data[n].count(old)==1,n
 data[n]=data[n].replace(old,new)
for n in ['README.md','INSTALL.md']:
 data[n]=data[n].replace(b'2.17.17 candidate',b'2.17.18 candidate').replace(b'## Object lists',b'''## Holding an arrow key

When a user nudges a selected item with an arrow key, treat a hold as one movement. Begin history on the first actual change. End on keyup, blur or a focus change. Ignore a repeat that would move past a boundary. Leave text editing to the focused input.

Check the distinction with actual coordinates. Hold Right through six repeats and release, then undo once to reach the start and redo once to reach the end. Tap Left twice and undo once. The object should be one step left of the end. Edit the title and use Shift+Left to select one character without moving the object.

## Object lists''')
data['test_repeat_group.py']=b"""from package import route
import unittest
class Hold(unittest.TestCase):
 def test_scope(self):
  q='Build a 3D furniture editor. Drag furniture on the floor. Show the object list.'
  text=route.guidance(q,True)
  for part in ['repeated keydowns until keyup','Separate taps undo separately','blur or focus change','Leave native inputs alone','capture loss','overlapping text']:
   self.assertIn(part,text)
  self.assertLessEqual(len(text),1450)
  for x in [q+' No keyboard controls.',q.replace('object list','shopping list'),'Build a document editor with a list of chapters.','Build a 3D museum. Drag to orbit the camera.']:
   self.assertNotIn('repeated keydowns',route.guidance(x,True))
"""
dest='UX-Instinct-v2.17.18-candidate.zip'
with zipfile.ZipFile(dest,'w') as z:
 for n,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(n),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
sys.path.insert(0,'release')
from package import route
for n in [113,114,108]:
 d=Path('../research-'+str(n))
 hint=route.guidance((d/'brief.txt').read_text().strip(),True)
 expected=(d/('proposed.txt' if n==108 else 'revised.txt')).read_bytes().strip().replace(old,new).decode()
 assert hint==expected
 if n==114:Path('revised.txt').write_text(hint)
 print(n,len(hint))

