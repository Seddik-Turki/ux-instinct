from pathlib import Path
import subprocess,sys
subprocess.run([sys.executable,'gallery.py'],check=True)
for f in ['verify.py','compare.py','replay.js','replay.html']:
 p=Path(f)
 s=p.read_text(encoding='utf8')
 if f in ('verify.py','compare.py'):
  s=s.replace("'tab':tap,","'tab':tap,'camera':['selected','moved','presetPose','after','undo','redo'],").replace("pictures=['selected'","pictures=['presetPose','after','selected'").replace('count==752','count==848')
 if f=='replay.html':
  s=s.replace('<option value="shift">','<option value="camera">Camera focus</option><option value="shift">')
 if f=='replay.js':
  s=s.replace('let step=0;',"""cues.camera=['Select the armchair from the list.','Press Right to move the chair.','Choose the front or north view. Keep focus on that camera button.','Press Right on the camera button. Did furniture move?','Undo the last edit.','Redo it.'];
let step=0;""").replace("const key=['canvas'","const key=mode==='camera'?['selected','moved','presetPose','after'][step]:['canvas'")
 p.write_text(s,encoding='utf8')
