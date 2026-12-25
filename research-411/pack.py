from pathlib import Path
import hashlib,zipfile
archive=next(Path('../research-401').glob('UX-*.zip'))
assert hashlib.sha256(archive.read_bytes()).hexdigest()=='733d0e4d41a0885b303c34487f17c4e4c590adebe222d46c54983926e95d35ad'
with zipfile.ZipFile(archive) as z:data={k:z.read(k) for k in z.namelist()}
s=Path('../research-408/fix/route.py').read_text(encoding='utf8')
anchor="   if 'On canvas shift/resize' in cue:"
assert s.count(anchor)==1
s=s.replace(anchor,"""   if 'srcdoc' not in cue and 'Archive current notes' in cue and 'On success retire composer' in cue:
    update='Use distinct text controls. Prefix SVG IDs. Test startup, first keystroke per field and Send. Guard empty history before grouping. Scope Undo and Redo to focused field per room. Keep selection. Skip IME preedit. On compositionend via addEventListener save confirmed text before blur. Preview versions. Archive current notes before restore. Make restore one undoable edit. Ctrl/Cmd+Z and redo from either field change BOTH texts. Offer Undo after restore. Reopen both versions with untouched chat. Persist changed keys only. Send once per room and visible draft revision at pointerdown or keyboard activation. Protect nonempty drafts on storage events and through click. On durable enqueue clear only that draft and its Undo immediately. Keep newer revisions. Test offline A, type B, reconnect, send B. Expect A then B. Retyping gets a unique ID. Never revive sent drafts. Close all tabs and verify drafts by stable room ID, never session or tab ID, in a fresh tab.'
    if len(stage+'Then, before finishing, apply this when relevant. '+update+' Keep the focal point, hierarchy and usable alternatives intact.')<=LIMIT:cue=update
"""+anchor)
for k in ['package/route.py','ux-instinct/scripts/route.py']:
 assert data[k]==Path('../research-408/fix/route.py').read_bytes()
 data[k]=s.encode()
for k in ['README.md','INSTALL.md']:data[k]=data[k].replace(b'2.18.4 candidate',b'2.18.6 candidate')
data['test_restore_queue.py']=b"""import unittest
from package import route
class RestoreQueue(unittest.TestCase):
 def test_history_chat(self):
  q='Build an editorial desk with an editable wall label, editable catalogue essay, version history to save and restore editions and team chat per entry. Use localStorage. Return standalone HTML.'
  s=route.guidance(q,True)
  for t in ['BOTH texts','durable enqueue','type B','Prefix SVG IDs','empty history','Test startup']:self.assertIn(t,s)
  self.assertLessEqual(len(s),route.LIMIT)
  self.assertNotIn('durable enqueue',route.guidance('Create a static gallery of framed paintings.',True))
"""
dest=Path('UX-Instinct-v2.18.6-candidate.zip')
with zipfile.ZipFile(dest,'w') as z:
 for k,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(k),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
print(hashlib.sha256(dest.read_bytes()).hexdigest())



