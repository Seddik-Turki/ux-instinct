from pathlib import Path
import re
prev=Path('../research-164')
def load(f):return (prev/f).read_text(encoding='utf8').replace('164','169').replace("['escape','blur','commit','hold']","['normal','return']")
def save(f,s):Path(f).write_text(s,encoding='utf8')
s=load('samples.py').replace("if mode=='blur':assert True in r['blur']","if mode=='return':assert r['afterTap']").replace("'first','undo','preview','release','redo','back'","'held','resume','tap','undo','back','redo'")
save('samples.py',s)
save('ballot_test.py',load('ballot_test.py'))
save('check_sequence.py',load('check_sequence.py').replace('==1024','==512').replace("mode=='escape'","mode=='return'"))
save('replay.html',re.sub('<option.*?</select>','<option value="normal">Release here</option><option value="return">Release elsewhere</option></select>',load('replay.html')))
s=load('replay.js')
s=s[:s.index(' const actions')]+""" const actions=['Start','Hold Right','Release and return','Tap Right','Undo tap','Undo hold','Redo hold','Redo tap']
 $('story').textContent=mode==='normal'?'Hold Right for five keydowns, release, then tap Right. Undo twice, then redo twice.':'Hold Right, switch focus and release elsewhere. Select the kiln again. After one more tap, Undo should return to the position at step 3.'
"""+s[s.index(" $('metric1')"):]
save('replay.js',s)
s=load('compare.py')
s=s[:s.index('s94=')]+s[s.index('def build('):]
s=s.replace(".replace('<script>',listener+'<script>',1)","").replace("    assert listener in code","")
s=s[:s.index("   task=")]+"""   task='Choose the kiln. Hold Right briefly and release. Tap Right once. Undo twice. Redo twice. Repeat after moving focus away while Right is held, releasing elsewhere and selecting the kiln again.'
"""+s[s.index("   rows.append"):]
s=s[:s.index(" s=re.sub")]+""" s=re.sub(r'<small>Both revisions.*?</small>','<small>Judge the layout first. Use Solo for space. Undo with Ctrl+Z and redo with Ctrl+Shift+Z. To compare a precise five-keydown hold, use the recorded steps.</small>',s)
 s=s.replace('__RECORDS__',json.dumps(rows).replace('<',r'\\u003c'))
"""+s[s.index(" s=s.replace('</details>',get"):]
save('compare.py',s)
