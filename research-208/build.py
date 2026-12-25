from pathlib import Path
import zipfile,hashlib
src=next(Path('../research-205').glob('UX*.zip'))
assert hashlib.sha256(src.read_bytes()).hexdigest()=='753f2cd2108a4e56dc4950d5ae69772999ab39560b69a4b0b999ce88871b4224'
with zipfile.ZipFile(src) as z:data={n:z.read(n) for n in z.namelist()}
def change(path,a,b):
 s=data[path].decode()
 assert s.count(a)==1,(path,a)
 data[path]=s.replace(a,b).encode()
original='End the group on blur or focus change.'
updated=original+' Ignore repeats unless the same key and object are still active. Never start a move on repeat.'
for n in ['package/route.py','ux-instinct/scripts/route.py','test_spatial.py','test_named_layout.py']:
 change(n,original,updated)
for n in ['README.md','INSTALL.md']:change(n,'2.17.44 candidate','2.17.45 candidate')
change('ux-instinct/references/continuity.md','## Interactive scenes','''## Interactive scenes

Hold an arrow while another object is selected by pointer. Test both clicking its list row and dragging it. Repeat the held key during the gesture and after the drop, before keyup. Never let those repeats move the new target. End the previous keyboard group at the change of focus or selection. Handle only a repeat of the active key on its original target. Release, then press again and confirm the new target moves once. Leave text selection and list navigation intact.''')
data['test_keyowner.py']=('''import unittest
from package import route
class Movement(unittest.TestCase):
 def test_scope(self):
  for q in '''+repr([Path('../research-'+str(k)+'/brief.txt').read_text() for k in [191,206,200]])+''':
   h=route.guidance(q,True)
   self.assertEqual('Never start a move on repeat' in h,'Arrow keys nudge' in h)
   self.assertLessEqual(len(h),1450)
   self.assertNotIn('Never start a move on repeat',route.guidance(q+' Mouse only.',True))
''').encode()
dest='UX-Instinct-v2.17.45-candidate.zip'
with zipfile.ZipFile(dest,'w') as z:
 for n,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(n),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
