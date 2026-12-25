from pathlib import Path
import hashlib,zipfile
prev=Path('../research-422')
archive=next(prev.glob('UX-*.zip'))
assert hashlib.sha256(archive.read_bytes()).hexdigest()=='2cb1bb5e2749b2840fdd0aeaebf05ed6007098826304de9183a123d21e393eec'
with zipfile.ZipFile(archive) as z:data={k:z.read(k) for k in z.namelist()}
src=prev/'candidate/route.py'
s=src.read_text(encoding='utf8')
a=s.index('def angular_checks(')
b=s.index('if len(cue)<=LIMIT:return cue',s.index('if scene_text_restore(msg)',a))
t=s[a:b]
for x,y in [
 ('Stay offline until reconnect. Retry by ID.', 'Retry by ID on reconnect.'),
 ('Keep UI. Check startup, phone fit. Use distinct names for storage and projection. Match uniform precision. Size before drawing.', 'Keep UI. Check startup, phone fit. Use distinct names for storage and projection. Match uniform precision. Size first.'),
 ('Turn on fixed pivot. Keep grab offset.', 'Use fixed pivot. Keep grab offset.'),
 ('At stops clamp pose, keep raw drag total.', 'Clamp pose, keep raw drag total.'),
 ('Owner alone commits on up.', 'Owner commits on up.'),
 ('Test axial and oblique arcs.', 'Test axial and oblique arcs. Shift-drag if free 4px/degree. Rebase on toggle.'),
 ('Test single-line Enter and Send separately on unchanged restored drafts.', 'Test single-line Enter and Send separately on unchanged restored drafts.'),
 ('Keep competing drafts. Never revive superseded drafts.', 'Keep competing drafts. Never revive superseded drafts.'),
 ('Fit scene clear of labels at desktop, split and phone widths. Separate projection and storage names. Match precision. Size before drawing.', 'Avoid scene/label overlap on desktop, split and phone. Distinguish projection/storage names. Match precision. Size first.'),
 ('Reproject grip on resize.', 'Reproject grip on resize. Shift-drag if free: 4px/degree. Rebase on toggle.'),
 ('Archive edits before restore. Restore text editions together.', 'Archive edits first. Restore text editions together.'),
 ('Keep pose and chat. Keep focus.', 'Keep pose, chat and focus.'),
 ('Preserve each edition and its typing history.', 'Keep typing history per edition.'),
 ('Verify message source.', 'Check postMessage source. Avoid direct frame reads.'),
 ('Isolate native Undo via titled srcdoc per field and project.', 'Isolate native Undo per field/project via titled srcdoc.'),
 ('Test Send and single-line Enter on restored drafts.', 'Test restored Send and single-line Enter.'),
 ('Send A, type B, undo to empty and again. Redo must recover only B.', 'Send A, type B, undo to empty and again. Redo only B.'),
 ('Keep files per draft. Use a real file picker.', 'Use real file picker per draft.'),
 ('Keep reply IDs and scroll.', 'Keep reply IDs and scroll.'),
 ('Clear on durable enqueue. Retry by ID on reconnect.', 'Clear on durable enqueue. Retry by ID online.'),
 ('Keep pose, chat and focus.', 'Keep pose and chat. Keep focus.'),
 ('Preserve grab offset.', 'Keep grab offset.'),
 ('Unwrap signed angles. Clamp pose, retain raw total.', 'Unwrap signed angles. Clamp pose, keep raw total.'),
 ('Save changes only. Skip preedit. Protect competing drafts.', 'Save edits only. Skip preedit. Protect competing drafts.'),
 ('Retire sent history across tabs. Keep later edits.', 'Retire sent history across tabs. Keep later edits.')]:
 t=t.replace(x,y)
s=s[:a]+t+s[b:]
Path('candidate/route.py').write_text(s,encoding='utf8')
for k in ['package/route.py','ux-instinct/scripts/route.py']:
 assert data[k].decode()==src.read_text(encoding='utf8')
 data[k]=s.encode()
for k in ['README.md','INSTALL.md']:data[k]=data[k].replace(b'2.18.11 candidate',b'2.18.12 candidate')
data['ux-instinct/references/commands.md']+=b'\n\n'+Path('precision.md').read_bytes()
data['ux-instinct/SKILL.md']=data['ux-instinct/SKILL.md'].replace(b'[scheduled sends,',b'[fine rotation, scheduled sends,')
data['test_precision.py']=Path('test_precision.py').read_bytes()
dest=Path('UX-Instinct-v2.18.12-candidate.zip')
with zipfile.ZipFile(dest,'w') as z:
 for k,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(k),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
print(hashlib.sha256(dest.read_bytes()).hexdigest())


