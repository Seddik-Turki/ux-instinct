from pathlib import Path
import hashlib,zipfile
base=Path('../research-375')
src=next(base.glob('UX-*.zip'))
assert hashlib.sha256(src.read_bytes()).hexdigest()=='f1308c1eea951da2788155e9f51cb505a34eaa3f60fecce610e5a221540477b9'
with zipfile.ZipFile(src) as z:data={k:z.read(k) for k in z.namelist()}
for k in ['README.md','INSTALL.md']:data[k]=data[k].replace(b'2.17.94 candidate',b'2.17.95 candidate')
for k in ['package/route.py','ux-instinct/scripts/route.py']:
 a=data[k].index(b'def angular_checks')
 b=data[k].index(b'def _guidance',a)
 cue=data[k][a:b]
 for old,new in [
  ('Check startup and narrow layouts.', 'Check startup and narrow layouts. Use distinct names for storage and projection.'),
  ('Pick visible geometry. Orbit separately. Rotate only selection about its fixed pivot.', 'Pick visible geometry. Separate orbit. Turn selection about its fixed pivot.'),
  ('Preserve grab offset. Intersect rays with rotation plane.', 'Keep grab offset. Intersect rays with rotation plane.'),
  ('On resize reproject the grip and keep pointer offset.', 'On resize reproject the grip with pointer offset.'),
  ('Focus the picked part. Arrow keys rotate in small steps. Group repeats.', 'Focus picked part. Arrow keys nudge. Group repeats.'),
  ('Ctrl/Cmd+Z and Shift redo only in scene focus. Never intercept typing or IME.', 'Ctrl/Cmd+Z and Shift redo only with scene focus. Ignore typing and IME.'),

  ('For standalone prose and chat, isolate native Undo in one titled srcdoc iframe per field per project.', 'Isolate native prose/chat Undo per field and project via titled srcdoc iframe.'),
  ('Match styles and Tab order.', 'Match style and Tab order.'),
  ('Save changed drafts only. Keep competing drafts. Exclude preedit.', 'Save changes only. Skip preedit. Keep competing drafts. Never revive superseded drafts.'),
  ('Retire sent history even on remote Send. Keep later edits.', 'Retire history on local or remote Send. Keep later edits.')]:
  assert cue.count(old.encode())==1,old
  cue=cue.replace(old.encode(),new.encode())
 data[k]=data[k][:a]+cue+data[k][b:]
data['test_revisions.py']=b'''import unittest
from package import route
class Revisions(unittest.TestCase):
 def test_distinct(self):
  q='Build a 3D design editor. Set each wing angle by dragging it'
  r=route.guidance(q+' and chat with a technician.',True)
  self.assertIn('distinct names for storage and projection',r)
  self.assertIn('Never revive superseded drafts',r)
  self.assertIn('Keep competing drafts',r)
  self.assertNotIn('superseded drafts',route.guidance(q,True))
'''
for name in ['integration.py','publishing.py','history.py']:
 f=base/name
 Path(name).write_text(f.read_text(encoding='utf8').replace('375','380').replace('368','375'),encoding='utf8')
dest=Path('UX-Instinct-v2.17.95-candidate.zip')
with zipfile.ZipFile(dest,'w') as z:
 for k,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(k),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
print(hashlib.sha256(dest.read_bytes()).hexdigest())
from release.package import route
print(len(route.angular_checks({'chat','outbox'},['--files','--thread'])))
