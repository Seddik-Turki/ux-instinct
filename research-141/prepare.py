from pathlib import Path
for n in ['compare.py','live.py','check_sequence.py','ballot_test.py','replay.html','replay.js','samples.py']:
 s=(Path('../research-136')/n).read_text(encoding='utf8').replace('136','141')
 s=s.replace("['plain','right','undo','escape']","['release','hold']").replace("mode=='plain'","mode=='release'").replace('range(7)','range(9)').replace('==448','==288')
 if n=='compare.py':
  s=s[:s.index('   task=')]+"""   task='Select the kiln. Hold Right, click the workbench while still holding Right, wait, then release. Tap Right once and undo twice. Did the workbench move before the fresh tap? Try the recorded sequence for precise coordinates.'
"""+s[s.index('   rows.append'):]
 if n=='replay.html':
  s=s[:s.index('<option')]+"""<option value="release">Release before switching</option><option value="hold">Hold through selection</option>"""+s[s.index('</select>'):]
 if n=='replay.js':
  s=s[:s.index(' const actions')]+""" const actions=['Start','Hold Right',mode==='hold'?'Select bench':'Release and select bench',mode==='hold'?'Repeat and release':'Wait','Fresh Right','Undo','Undo again','Redo','Redo again']
 $('story').textContent='Compare how each app handles a held key when selection changes. Check the second object before the fresh tap and whether two Undos restore both.';
 $('metric1').textContent='Kiln X';
 $('metric2').textContent='Bench X';
 """+s[s.index(" $('move')"):]
  s=s.replace(' / 7',' / 9').replace('step===6','step===8').replace('%7','%9')
 if n=='samples.py':
  s=s.replace("for i in r[k][1]","for i in (r[k][1][0],r[k][0][0])").replace("'start','held','otherMove','next','drop','undo','redo'","'start','held','selected','released','fresh','undo','undo2','redo','redo2'")
 Path(n).write_text(s,encoding='utf8')
