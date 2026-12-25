from pathlib import Path
import zipfile,hashlib
src=next(Path('../research-220').glob('UX*.zip'))
assert hashlib.sha256(src.read_bytes()).hexdigest()=='d6f5c41c2d777c040e4c6dd5f039af1e859f11b305877137e1bc44541ca8f302'
with zipfile.ZipFile(src) as z:data={n:z.read(n) for n in z.namelist()}
def change(n,a,b):
 s=data[n].decode()
 assert s.count(a)==1,(n,a)
 data[n]=s.replace(a,b).encode()
for n in ['README.md','INSTALL.md']:change(n,'2.17.49 candidate','2.17.50 candidate')
for n in ['package/route.py','ux-instinct/scripts/route.py']:
 change(n,"'Switch away and back.').replace(anchor,'Queue before await. '","'Switch and return.').replace('On Send success keep','Clear on enqueue. Keep').replace(anchor,'Queue before await. '")
for n in ['package/route.py','ux-instinct/scripts/route.py','test_spatial.py','test_named_layout.py']:
 change(n,'Click or Tab to select. Arrow keys nudge that object in screen directions by a small step.', 'Select by Tab, row or canvas click. Arrow keys nudge selection in small screen-relative steps.')
change('ux-instinct/references/continuity.md','## Conversations','''## Conversations

An offline message becomes queued when the outbox accepts the local write. Remove that revision from editable drafts then, even while delivery is pending. Keep queued messages visible in the transcript. Force a failed write, retry, type a new sentence immediately, reconnect twice, and verify one delivery with the new text still private. Sending identical text deliberately later should produce a second message.''')
change('ux-instinct/references/continuity.md','## Interactive scenes','''## Interactive scenes

Try arrows after selecting the same item through the list and directly on the canvas. For a new editor, a piece click can target the piece while a background click targets camera controls. Make the active target clear. Preserve an established camera mapping in an existing app and keep an accessible path to object movement.''')
data['test_acceptance.py']=('''import unittest
from package import route
class Acceptance(unittest.TestCase):
 def test_handoff(self):
  for q in '''+repr([Path(f'../research-{n}/brief.txt').read_text() for n in [219,212,206]])+''':
   h=route.guidance(q,True)
   self.assertIn('Clear on enqueue. Keep any iframe',h)
   self.assertIn('Queue before await.',h)
   self.assertIn('Ignore blur saves',h)
   self.assertLessEqual(len(h),1450)
   self.assertNotIn('Clear on enqueue',route.guidance(q.replace('localStorage','a server'),True))
 def test_edit(self):
  q='''+repr(Path('../research-218/brief.txt').read_text())+'''
  self.assertIn('row or canvas click',route.guidance(q,True))
  self.assertNotIn('row or canvas click',route.guidance(q+' Mouse only.',True))
''').encode()
dest='UX-Instinct-v2.17.50-candidate.zip'
with zipfile.ZipFile(dest,'w') as z:
 for n,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(n),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')

