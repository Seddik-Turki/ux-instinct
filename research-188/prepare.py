from pathlib import Path
import re
src=Path('../research-181')
for name in ['compare.py','check_sequence.py','ballot_test.py','live.py','replay.html','replay.js']:
 s=(src/name).read_text(encoding='utf8').replace('181','188')
 if name.endswith('.py') and name!='ballot_test.py':s="import sys\nsys.path.append('../research-181')\n"+s
 if name=='compare.py':
  s=re.sub("   task='.*'","   task='Select the piano. Hold Right, then release and Undo. Drag the piano but cancel with Escape before release. Redo should still restore the keyboard move. Check the recordings for focus loss during a hold or drag.'",s)
  s=s.replace('both views','each interruption')
 if name=='check_sequence.py':
  s=s.replace("['switch','same','touch','two','persist']","['key','escape','blur']").replace("mode=='switch'","mode=='key'").replace('==1280','==768')
 if name=='replay.html':s=re.sub(r'<option.*?</select>','<option value="key">Blur during a hold</option><option value="escape">Undo then Escape</option><option value="blur">Undo then lose focus</option></select>',s)
 if name=='replay.js':
  s=re.sub(r' const actions=.*'," const actions=mode==='key'?['Select piano','Hold Right','Lose focus','Refocus and tap Right','Undo tap','Undo hold','Redo hold','Redo tap']:['Select piano','Hold Right','Undo','Drag','escape'===mode?'Escape':'Lose focus','Release pointer','Redo','Undo again']",s)
  s=re.sub(r" \$\('story'\).*"," $('story').textContent=mode==='key'?'Release Right outside the app after focus moves. Return to the piano and tap Right. The first Undo should remove just the tap.':'Undo a keyboard move. Drag the piano, cancel and release. Redo should bring back the keyboard move.'",s)
 Path(name).write_text(s,encoding='utf8')
