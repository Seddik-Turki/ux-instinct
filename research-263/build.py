from pathlib import Path
import hashlib,zipfile
src=next(Path('../research-260').glob('UX*.zip'))
assert hashlib.sha256(src.read_bytes()).hexdigest()=='923ed12eef54a65aa005205d65d68a63b6a88feaa6bea9f58bd2a43f9262bcbd'
with zipfile.ZipFile(src) as z:data={k:z.read(k) for k in z.namelist()}
for k in ['README.md','INSTALL.md']:data[k]=data[k].replace(b'2.17.60 candidate',b'2.17.61 candidate')
for k in ['package/route.py','ux-instinct/scripts/route.py','test_spatial.py','test_named_layout.py']:
 s=data[k].decode()
 for old,new in [('On canvas shift/resize rebase at last pointer or cancel before move/up.', 'On canvas shift/resize remap last pointer to floor before move/up. Keep pose.'),('Select by Tab, row or canvas click.', 'Focus by Tab, row or canvas click.'),('Group repeated keydowns until keyup as one undo step. End the group on blur or focus change.', 'Group repeated keydowns until keyup, blur or focus change as one undo step.')]:
  assert old in s,(k,old)
  s=s.replace(old,new)
 data[k]=s.encode()
k='ux-instinct/references/continuity.md'
s=data[k].decode()
mark='Try arrows after selecting the same item'
assert s.count(mark)==1
data[k]=s.replace(mark,"""After a piece click, inspect the actual keydown target. Preventing the default pointerdown can leave focus on the page body. Focus the canvas or a matching item control without scrolling. Accept movement from both the canvas and the focused inventory button. When Tab reaches a different piece, target that row. Keep editable fields and camera controls independent. Test Right, Undo and Redo by each path.

When the floor projection is valid, preserve the preview through a layout change. Keep the original pose separately for history. A safe cancellation protects the previous state but discards the gesture. Shift the canvas twice in opposite directions and compare after each small movement with an unchanged page.

"""+mark).encode()
data['test_stage_focus.py']=Path('test_stage_focus.py').read_bytes()
dest='UX-Instinct-v2.17.61-candidate.zip'
with zipfile.ZipFile(dest,'w') as z:
 for k,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(k),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
print(hashlib.sha256(Path(dest).read_bytes()).hexdigest())
