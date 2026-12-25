from pathlib import Path
for n in ['compare.py','live.py','check_sequence.py','ballot_test.py','replay.html','replay.js','samples.py']:
 s=(Path('../research-141')/n).read_text(encoding='utf8').replace('141','146')
 s=s.replace("['release','hold']","['frame','key']").replace("mode=='release'","mode=='frame'").replace('range(9)','range(6)').replace('==288','==192')
 if n=='compare.py':
  s=s.replace('def build(page',"""listener=listener.replace("window.dispatchEvent(new Event('blur'));ping('Focus loss simulated')", "const dest=document.createElement('iframe');dest.style='position:fixed;top:0;left:0;width:1px;height:1px;border:0';dest.tabIndex=-1;dest.setAttribute('title','Focus test');document.body.append(dest);let seen=false;window.addEventListener('blur',ev=>{seen=ev.isTrusted},{once:true});dest.contentWindow.focus();setTimeout(()=>{window.focus();dest.remove();ping(seen?'Focus changed and returned':'Focus change unavailable')},260)")
def build(page""")
  s=s[:s.index('   task=')]+"""   task='Choose Interrupt drag, then drag the kiln and keep holding as focus moves away. Continue moving and release. Check whether the kiln stayed at its starting point. For keyboard movement, replay Hold Right to inspect what happens after focus returns.'
"""+s[s.index('   rows.append'):]
  s=s.replace('Simulate focus loss','Interrupt drag').replace('simulate focus loss','move focus to a temporary frame')
 if n=='replay.html':
  s=s[:s.index('<option')]+"""<option value="frame">Drag across focus loss</option><option value="key">Hold Right across focus loss</option>"""+s[s.index('</select>'):]
 if n=='replay.js':
  s=s[:s.index(' const actions')]+""" const actions=['Start',mode==='key'?'Hold Right':'Drag','Focus leaves','Focus returns',mode==='key'?'Repeat Right':'Move again','Release']
 $('story').textContent=mode==='key'?'Keep completed arrow steps. Watch for additional movement from the same held key after returning to the list.':'A drag interrupted before release should restore the original coordinates and stay cancelled.';
 $('metric1').textContent='Kiln X';
 $('metric2').textContent='Kiln Z';
 """+s[s.index(" $('move')"):]
  s=s.replace(' / 9',' / 6').replace('step===8','step===5').replace('%9','%6')
 if n=='samples.py':
  s=s.replace("(r[k][1][0],r[k][0][0])","r[k][1]").replace("'start','held','selected','released','fresh','undo','undo2','redo','redo2'","'start','held','away','back','moved','released'")
 Path(n).write_text(s,encoding='utf8')

