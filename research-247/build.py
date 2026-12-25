from pathlib import Path
import zipfile,hashlib
src=next(Path('../research-243').glob('UX*.zip'))
assert hashlib.sha256(src.read_bytes()).hexdigest()=='b3d37389eda19dc05d4bfb24f4d9401797936e826424c0c36daf4d031d44532a'
with zipfile.ZipFile(src) as z:data={n:z.read(n) for n in z.namelist()}
for n in ['README.md','INSTALL.md']:data[n]=data[n].replace(b'2.17.55 candidate',b'2.17.56 candidate')
old='UX Instinct - Design first. Follow the brief and design skill. For new UI, implement the visual draft and primary flow first. For existing UI, start from the current design. Then, before finishing, apply this when relevant. '
new='UX Instinct - Design first. Follow the brief and design skill. Draft new UI and main flow before UX checks. '
note=' On resize mid-drag rebase the grab offset at the last pointer or cancel. Test release with no motion, then 2px.'
for n in ['package/route.py','ux-instinct/scripts/route.py']:
 s=data[n].decode()
 mark="    cue+=local_layout_recovery(msg)"
 assert s.count(mark)==1
 s=s.replace(mark,mark+'\n    cue+='+repr(note))
 mark2="   return (stage+'Then, before finishing, apply this when relevant. '+cue"
 assert s.count(mark2)==1
 s=s.replace(mark2,"   if 'On resize mid-drag' in cue:\n    return "+repr(new)+"+cue+' Keep the focal point, hierarchy and usable alternatives intact.'\n"+mark2)
 data[n]=s.encode()
# Update only the changed literals of the two frozen prompt snapshots.
for n in ['test_named_layout.py','test_spatial.py']:
 s=data[n].decode()
 assert old+'Only the grabbing pointer' in s
 s=s.replace(old+'Only the grabbing pointer',new+'Only the grabbing pointer')
 s=s.replace(' Make existing object names focusable buttons.',note+' Make existing object names focusable buttons.')
 data[n]=s.encode()
n='ux-instinct/references/continuity.md'
data[n]=data[n].replace(b'## Interactive scenes\n',b'''## Interactive scenes

Narrow the viewport or open a sidebar while dragging. First release without moving. Repeat with a two-pixel move before release. A changed viewport can invalidate the pointer offset even when no pointermove fires. Check both paths. Preserve the world pose by mapping the previous client point through the updated canvas bounds and camera, recomputing its offset to the current preview, then applying the new point. Keep the original Undo snapshot. If the projection is unavailable or strict pointer alignment is essential, cancel and restore without committing. Test Escape, Undo and Redo. Keep resizing alone out of object history.
''')
data['test_resize_drag.py']=Path('test_resize_drag.py').read_bytes()
dest='UX-Instinct-v2.17.56-candidate.zip'
with zipfile.ZipFile(dest,'w') as z:
 for n,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(n),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
