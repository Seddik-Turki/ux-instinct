from pathlib import Path
import zipfile,hashlib
archive=next(Path('../research-420').glob('UX-*.zip'))
assert hashlib.sha256(archive.read_bytes()).hexdigest()=='d51eaa2def0b8697a3011a2bb4888a1b1d2b4d5b3712e8ebca38b045bd6cc7e2'
with zipfile.ZipFile(archive) as z:data={k:z.read(k) for k in z.namelist()}
src=Path('../research-420/candidate/route.py')
s=src.read_text(encoding='utf8')
a=s.index("    cue=('UX Instinct",s.index('if scene_text_restore(msg)'))
b=s.index("     if 'outbox'",a)
s=s[:a]+"""    cue=('UX Instinct - Design first. Check startup. Fit scene clear of labels at desktop, split and phone widths. Separate projection and storage names. Match precision. Size before drawing. '
         'Pick visible geometry. Separate orbit. Preserve grab offset. Raycast pivot plane. Unwrap signed angles. Clamp pose, retain raw total. Guard pivot. Edge-on lock perpendicular to projected axle. Reproject grip on resize. '
         'Owner commits on up. Escape, Tab away, blur, cancel or lost capture restores pose and redo. Ignore late release. Focus picked part. Arrow keys nudge. Group repeats to keyup. Ctrl/Cmd+Z, Shift redo in scene or slider. Ignore typing and IME. '
         'Clone both texts. Archive edits before restore. Restore text editions together. Offer Undo. Keep pose and chat. Keep focus. Undo local typing first, then BOTH texts from either field. Preserve each edition’s typing history. Test immediate Ctrl+Shift+Z twice to replay restore then typing. Reopen.')
    if matched & {'chat','outbox'}:
     cue+=' Prefix SVG IDs. Test Send and single-line Enter on restored drafts. Respect multiline and IME. Isolate native Undo via titled srcdoc per field and project. Match style. Verify message source. Save changes only. Skip preedit. Protect competing drafts. Send once per revision. Retire sent history across tabs. Keep later edits. Send A, type B, undo to empty and again. Redo must recover only B.'
""".replace('edition’s','edition and its')+s[b:]
Path('candidate/route.py').write_text(s,encoding='utf8')
for k in ['package/route.py','ux-instinct/scripts/route.py']:
 assert data[k]==src.read_bytes()
 data[k]=s.encode()
for k in ['README.md','INSTALL.md']:data[k]=data[k].replace(b'2.18.10 candidate',b'2.18.11 candidate')
data['ux-instinct/references/commands.md']+=b'\n\n'+Path('history.md').read_bytes()
data['test_typing_history.py']=b"""import unittest
from package import route
class RestoreTyping(unittest.TestCase):
 def test_history(self):
  q='Build a 3D packaging editor. Drag the lid around its hinge. Edit a label and instructions. The studio saves and restores earlier versions of the writing. Add team chat and a message outbox. Return standalone HTML.'
  s=route.guidance(q,True)
  for t in ['replay restore then typing','Keep focus','Retire sent history','Arrow keys']:self.assertIn(t,s)
"""
dest=Path('UX-Instinct-v2.18.11-candidate.zip')
with zipfile.ZipFile(dest,'w') as z:
 for k,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(k),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
print(hashlib.sha256(dest.read_bytes()).hexdigest())

