from pathlib import Path
import zipfile,hashlib
src=next(Path('../research-202').glob('UX*.zip'))
assert hashlib.sha256(src.read_bytes()).hexdigest()=='c665eda8ea7de52b3dfb71475da20610ec17d72cd489d38e87a89bb5c4af255b'
with zipfile.ZipFile(src) as z:data={n:z.read(n) for n in z.namelist()}
def change(path,a,b):
 s=data[path].decode()
 assert s.count(a)==1
 data[path]=s.replace(a,b).encode()
for n in ['package/route.py','ux-instinct/scripts/route.py']:
 change(n,"'Type without clicking.'","'Focus before await. Type without clicking.'")
 change(n,'Check scripts parse, editors open, 320px fit.', 'Check scripts parse, editors open, 320px.')
for n in ['README.md','INSTALL.md']:change(n,'2.17.43 candidate','2.17.44 candidate')
p='ux-instinct/references/continuity.md'
change(p,'## Conversations','''## Conversations

With a keyboard, click Send and immediately type another sentence. Check the very first character. When the composer owns focus, let it accept the next draft before waiting on storage or delivery. Retain the outgoing revision until success. During a delayed send, move to another field. Completion must leave that field focused. On failure keep both the failed revision and any newer typing recoverable. Avoid forcing a mobile keyboard open.

Open the same item in two tabs. Edit its description in one and draft a message in the other. Save the description, close both tabs in each order, then reopen and inspect both fields. A whole-record save from an older tab can erase an unrelated draft. Update only changed fields against current storage. With explicit Save, keep recoverable unfinished work separate from the published value. Offer Resume only when needed and safe to store. Respect Cancel and deliberate discard.''')
change(p,'## Interactive scenes','''## Interactive scenes

Nudge one object with an arrow and undo. Drag a different object and press Escape. Repeat with focus leaving the viewer and with pointer capture lost before release. Redo should move only the first object. Then finish a real drag. That new edit should replace the previous redo path. Compare coordinates at release and after reload where persistence is supported.''')
data['test_sendfocus.py']=('''import unittest
from package import route
class FirstKey(unittest.TestCase):
 def test_focus(self):
  for q in '''+repr([Path('../research-'+str(n)+'/brief.txt').read_text() for n in [189,193,197,200]])+''':
   h=route.guidance(q,True)
   self.assertIn('Focus before await. Type without clicking.',h)
   self.assertLessEqual(len(h),1450)
''').encode()
dest='UX-Instinct-v2.17.44-candidate.zip'
with zipfile.ZipFile(dest,'w') as z:
 for n,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(n),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
