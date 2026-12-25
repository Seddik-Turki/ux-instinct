from pathlib import Path
import hashlib,zipfile
src=next(Path('../research-271').glob('UX*.zip'))
assert hashlib.sha256(src.read_bytes()).hexdigest()=='910912addfc9c051eab2704acd20f82e9d958a367c1e1149696b8ccd6ee31ebf'
with zipfile.ZipFile(src) as z:data={k:z.read(k) for k in z.namelist()}
for k in ['README.md','INSTALL.md']:data[k]=data[k].replace(b'2.17.63 candidate',b'2.17.64 candidate')
for k in ['package/route.py','ux-instinct/scripts/route.py','test_named_layout.py','test_spatial.py']:
 old=b'Measure canvas labels, move or hide collisions and keep them off objects.'
 assert old in data[k],k
 data[k]=data[k].replace(old,b'Measure canvas labels. Try clear spots off objects before hiding. Move hit areas too.')
k='ux-instinct/references/continuity.md'
for mark,paragraph in [
 (b'Verify actual geometry',b'For labels tied to objects, orbit until two pieces line up on a small screen. Reserve space for the selected item and any drag readout. Try nearby positions above and beside the object, accounting for other badges and projected geometry. Use a short leader line when the association is ambiguous. Hide a secondary badge only if an alternate way to select the item remains. Test a click at its new centre and at the vacated spot. Count how many labels remain visible alongside overlap counts.'),
 (b'Open the same record twice.',b'Open a second editor before saving. Add text at the start in the first tab, save and type a chat draft. Return to the second tab and append text. A clean editor should see the latest version. For a dirty one preserve both edits or surface the conflict. Undo and redo locally, close both tabs in reverse order, then reopen. Check the entire document and unsent draft. Compare with opening the second editor after saving.')]:
 assert mark in data[k]
 data[k]=data[k].replace(mark,paragraph+b'\n\n'+mark,1)
data['test_badge.py']=b"""import unittest
from package import route
class Badge(unittest.TestCase):
 def test_badge(self):
  h=route.guidance('Build a 3D stage planner. Drag props around the floor and orbit the camera. Include an inventory of objects with live coordinates.',True)
  self.assertIn('Move hit areas too',h)
  self.assertNotIn('Move hit areas too',route.guidance('Build a product gallery with thumbnails.',True))
"""
dest='UX-Instinct-v2.17.64-candidate.zip'
with zipfile.ZipFile(dest,'w') as z:
 for k,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(k),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
print(hashlib.sha256(Path(dest).read_bytes()).hexdigest())
