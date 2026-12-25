from pathlib import Path
import hashlib,zipfile
src=next(Path('../research-263').glob('UX*.zip'))
assert hashlib.sha256(src.read_bytes()).hexdigest()=='456a973fa6fc92d2bffa0d34b563a823d56ba08b5bd2b14a7bc3f0300fb7fbaa'
with zipfile.ZipFile(src) as z:data={k:z.read(k) for k in z.namelist()}
for k in ['README.md','INSTALL.md']:data[k]=data[k].replace(b'2.17.61 candidate',b'2.17.62 candidate')
for k in ['package/route.py','ux-instinct/scripts/route.py','test_spatial.py','test_named_layout.py']:
 old=b'Focus by Tab, row or canvas click. Arrow keys nudge selection in small screen-relative steps.'
 assert old in data[k]
 data[k]=data[k].replace(old,b'Focus by Tab, row or canvas click. Arrow keys nudge selection. Only focused item or canvas. Ignore camera buttons. Test render and picking.')
 data[k]=data[k].replace(b'Ignore repeats unless the same key and object are still active.',b'Repeat same key/item only.').replace(b'Keep focus, bounds and undo. Group repeated keydowns until keyup, blur or focus change as one undo step.',b'Small steps in screen axes. Undo repeated keydowns until keyup, blur or focus change together.')
k='ux-instinct/references/continuity.md'
mark=b'After a piece click, inspect'
assert mark in data[k]
data[k]=data[k].replace(mark,b'''Verify actual geometry is visible before scoring input. An empty canvas can still receive clicks and show coordinates in a list. For WebGL inspect shader compile and link errors before claiming a device is unsupported. Click the visible middle of a piece in the initial and side views. Assert that only its coordinates change after a small drag. For custom projection, check that projecting a floor point and unprojecting its screen position returns the same point after resize. Select one item, Tab to a different item and press Right. Only the focused item should move. Focus a camera preset and press Right again. No furniture should move and Undo should still reverse the previous edit.

'''+mark)
data['test_scene_target.py']=b"""from package import route
import unittest
class Target(unittest.TestCase):
 def test_target(self):
  h=route.guidance('Build a 3D stage editor. Drag props on a floor and orbit the camera. Include a scenery inventory showing live X and Z coordinates.',True)
  for phrase in ['Only focused item','Ignore camera buttons','Test render and picking']:
   self.assertIn(phrase,h)
 def test_viewer(self):
  self.assertNotIn('Only focused item',route.guidance('Build a read-only orbit viewer for a single 3D model.',True))
"""
dest='UX-Instinct-v2.17.62-candidate.zip'
with zipfile.ZipFile(dest,'w') as z:
 for k,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(k),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
print(hashlib.sha256(Path(dest).read_bytes()).hexdigest())
