from pathlib import Path
import hashlib,zipfile
src=next(Path('../research-252').glob('UX*.zip'))
assert hashlib.sha256(src.read_bytes()).hexdigest()=='893de1e5919174d58a54fe47470f41e197cb6c4dc015ca5707329cfaea7c6fc3'
with zipfile.ZipFile(src) as z:data={k:z.read(k) for k in z.namelist()}
for k in ['README.md','INSTALL.md']:data[k]=data[k].replace(b'2.17.57 candidate',b'2.17.58 candidate')
old='On resize mid-drag rebase the grab offset at the last pointer or cancel.'
new='On canvas shift/resize rebase at last pointer or cancel before move/up.'
for k in ['package/route.py','ux-instinct/scripts/route.py','test_named_layout.py','test_spatial.py']:
 s=data[k].decode()
 assert old in s
 data[k]=s.replace(old,new).replace('On resize mid-drag','On canvas shift/resize').encode()
data['test_resize_drag.py']=data['test_resize_drag.py'].replace(b'On resize mid-drag',b'On canvas shift/resize').replace(b"'last pointer',",b"'last pointer','before move/up',")
k='ux-instinct/references/continuity.md'
s=data[k].decode()
mark='Narrow the viewport or open a sidebar while dragging.'
assert s.count(mark)==1
data[k]=s.replace(mark,"""While holding an object still, move the canvas down one header height without resizing it. Release without moving, then repeat with a tiny horizontal motion. A resize observer alone misses a position change. Compare the current canvas rectangle with the previous one on both pointermove and pointerup. For a translated canvas with a fixed camera, remap the last client point to the ground and add the ground difference to the grab anchor before applying the latest pointer motion. Keep the initial pose for Escape and Undo. If you cancel instead, confirm Redo survives and the next drag works.

"""+mark).encode()
dest='UX-Instinct-v2.17.58-candidate.zip'
with zipfile.ZipFile(dest,'w') as z:
 for k,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(k),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
print(hashlib.sha256(Path(dest).read_bytes()).hexdigest())
