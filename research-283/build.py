from pathlib import Path
import zipfile,hashlib
src=next(Path('../research-279').glob('UX*.zip'))
assert hashlib.sha256(src.read_bytes()).hexdigest()=='a5905a43ba40d5a5381672671c3a839519d4f5aec2aad3361d252f5b24a11ebe'
with zipfile.ZipFile(src) as z:data={k:z.read(k) for k in z.namelist()}
for k in ['README.md','INSTALL.md']:data[k]=data[k].replace(b'2.17.65 candidate',b'2.17.66 candidate')
a=b'Save on drop, keyup, Undo and Redo, never mid-drag.'
b=b'Save on drop, key release/blur, Undo and Redo, never mid-drag.'
for k in ['package/route.py','ux-instinct/scripts/route.py','test_named_layout.py','test_spatial.py']:
 assert a in data[k]
 data[k]=data[k].replace(a,b)
k='ux-instinct/references/continuity.md'
text=data[k].decode()
anchor='Hold an arrow while another object'
assert text.count(anchor)==1
text=text.replace(anchor,'''For scenes that save positions, hold Right through three repeats. Move focus outside the scene and release there. Return and reload before touching anything else. The last completed keyboard adjustment should survive even if the scene never received keyup. Commit the active keyboard group once on focus loss using its original object ID. Keep unfinished pointer previews out of that save. Repeat with a separate tap and undo twice to check the two history entries.

'''+anchor)
data[k]=text.encode()
data['test_focus_recovery.py']=b"""import unittest
from package import route
class Recovery(unittest.TestCase):
 def test_focus(self):
  s=route.guidance('''"""+Path('../research-275/brief.txt').read_bytes().strip()+b"""''',True)
  for part in ['key release/blur','never mid-drag','Leave native inputs alone','blur or focus change']:self.assertIn(part,s)
  self.assertLessEqual(len(s),1450)
"""
dest='UX-Instinct-v2.17.66-candidate.zip'
with zipfile.ZipFile(dest,'w') as z:
 for k,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(k),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
print(hashlib.sha256(Path(dest).read_bytes()).hexdigest())

