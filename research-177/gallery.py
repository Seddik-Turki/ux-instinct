from pathlib import Path
import re
def load(f):return (Path('../research-175')/f).read_text(encoding='utf8').replace('175','177').replace("['Review','Revision']","['Review']").replace("['tap','hold']","['switch','same']")
def save(f,s):Path(f).write_text(s,encoding='utf8')
save('ballot_test.py',load('ballot_test.py'))
save('check_sequence.py',load('check_sequence.py').replace('==512','==256').replace("mode=='hold'","mode=='switch'"))
s=load('compare.py').replace('Bayline · Title and movement','Limelight · Stage planner').replace('2.17.18','2.17.35')
s=s[:s.index('   task=')]+"""   task='Select the blue piano from the list. Hold Right briefly. Switch to the overhead view, select the red sofa and tap Right. Undo twice and redo twice. Compare with the same steps in one view. Try dragging the piano and pressing Escape before release.'
"""+s[s.index('   rows.append'):]
s=s.replace('Use the recorded steps to compare a tap with a five-keydown hold.','Use the recorded steps to see both views. The table shows coordinates measured in the original apps.').replace('padding:4px 14px','padding:6px 4px').replace('#frames td,','#replay table{width:100%;table-layout:fixed;border-collapse:collapse}#replay td,#replay th{font-variant-numeric:tabular-nums;overflow-wrap:anywhere}#replay th:first-child{width:16%}#frames td,')
save('compare.py',s.split("build('Revision'")[0])
s=load('replay.html')
s=re.sub('<option.*?</select>','<option value="switch">Change view</option><option value="same">Keep view</option></select>',s)
s=s.replace('id="metric2"></th>','id="metric2"></th><th>Lamp</th>').replace('Kiln X and Z in metres. Closed means the title field is hidden.','Values are X, Z in metres. Watch for any movement of the untouched lamp.')
save('replay.html',s)
s=load('replay.js')
s=s[:s.index(' const actions')]+""" const actions=['Piano selected','Hold Right',mode==='switch'?'Overhead · select sofa':'Select sofa','Tap Right','Undo sofa','Undo piano','Redo piano','Redo sofa']
 $('story').textContent='Hold Right for five keydowns, release, then move a second object. The first Undo should restore the sofa alone. The second should restore the piano in one step.'
 $('metric1').textContent='Piano'
 $('metric2').textContent='Sofa'
"""+s[s.index("  $('move')"):]
save('replay.js',s.replace('i<2;i++','i<3;i++'))
