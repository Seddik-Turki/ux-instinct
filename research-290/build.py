from pathlib import Path
import zipfile,hashlib
src=next(Path('../research-283').glob('UX*.zip'))
assert hashlib.sha256(src.read_bytes()).hexdigest()=='8eeae2a5c6fd1e1ff365d6013cea9e2b038c5fcd47eef36c1d9cf65516bc0550'
with zipfile.ZipFile(src) as z:data={k:z.read(k) for k in z.namelist()}
for k in ['README.md','INSTALL.md']:data[k]=data[k].replace(b'2.17.66 candidate',b'2.17.67 candidate')
for k in ['package/route.py','ux-instinct/scripts/route.py']:
 s=data[k].decode()
 a=" return text+'Test controls at short heights. Keep hierarchy and alternatives.'"
 assert s.count(a)==1
 s=s.replace(a,""" text+='Test controls at short heights. Keep hierarchy and alternatives.'
 resolved=text.replace('both drafts selectable on reopen.', 'both drafts selectable on reopen. Save keeps both. Reopen chosen version.')
 if len(resolved)>LIMIT:
  resolved=resolved.replace('Preserve design. Draft new UI and main flow before UX checks.', 'Design UI and flow before UX checks.').replace('Undo and redo both via browser Undo and shortcuts separately.', 'Test browser Undo and shortcut undo/redo.')
 return resolved if len(resolved)<=LIMIT else text""")
 data[k]=s.encode()
k='ux-instinct/references/continuity.md'
s=data[k].decode()
where='Change the same sentence differently in two tabs.'
assert s.count(where)==1
s=s.replace(where,'''A normal Save updates the active version. Only an explicit conflict decision can discard an alternative. Keep the choice next to the affected field while versions differ. Preview each in full and let the user keep or combine them. Check the versions again before resolving. A newer edit from another tab must remain available.

Start composing a change in one tab. Save a different change to the same text in another tab. Finish the first change, click Save, close both and reopen. Select the other version through the UI. For a message check that Send posts the selected version once. For a document save it, reopen and compare the entire text. Storage keys alone cannot show that the user can recover their work.

'''+where)
data[k]=s.encode()
data['test_resolution.py']=b"""import unittest
from package import route
class Drafts(unittest.TestCase):
 def test_local(self):
  q='Build a dispatch desk to revise a visitor briefing and message a guide. Include an offline switch. Use localStorage as the simulated backend. Return standalone HTML.'
  for suffix in ['', ' Include a tide chart.']:
   h=route.guidance(q+suffix,True)
   self.assertIn('Save keeps both. Reopen chosen version.',h)
   self.assertLessEqual(len(h),1450)
   if suffix:self.assertIn('chart axes',h)
  for suffix in [' No storage.', ' Single tab only.']:
   self.assertNotIn('Save keeps both',route.guidance(q+suffix,True))
"""
dest=Path('UX-Instinct-v2.17.67-candidate.zip')
with zipfile.ZipFile(dest,'w') as z:
 for k,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(k),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
print(hashlib.sha256(dest.read_bytes()).hexdigest())


