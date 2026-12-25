from pathlib import Path
for file in ['compare.py','replay.html','replay.js','ballot_test.py','verify.py','responsive.py']:
 s=Path('../research-253',file).read_text(encoding='utf8').replace('253','254')
 s=s.replace("{'canvas':tap,'list':tap,'narrow':drag,'fixed':drag}","{k:drag for k in ['shift','steady','narrow','fixed']}")
 if file=='compare.py':
  s=s.replace('from common import *',"sys.path.insert(0,str(lab.parent/'research-253'))\nfrom common import *").replace("[(254,'Switchyard'","[(253,'Switchyard'").replace('out/(f.stem','lab/(f.stem').replace('turn{n}','shift{n}').replace('Park layout','Page shift').replace('Round 254 · Switchyard','Round 254 · Page shift')
  s=s[:s.index('   task=')]+"""   task='Drag the pyramid. In the recorded tests the park moves down 52 pixels, as if a header appeared. Compare the final position with a stationary page. The live versions keep their original layout.'
"""+s[s.index('   rows.append'):]
 if file=='verify.py':
  s=s.replace("n='outputs'","n='.'").replace('count==352','count==448')
 if file=='replay.html':
  s=s[:s.index('<option')]+"""<option value="shift">Page moves · release</option><option value="steady">Page still · release</option><option value="narrow">Page moves · 2px</option><option value="fixed">Page still · 2px</option>"""+s[s.index('</select>'):]
 if file=='replay.js':
  s="""const cues={};
for(const mode of ['narrow','fixed','shift','steady'])cues[mode]=['Start at 1280 pixels wide.','Drag the pyramid 45 pixels right and 21 down. Keep holding.',['shift','narrow'].includes(mode)?'Move the whole park down 52 pixels. Keep the pointer still.':'Keep the page still.',['shift','steady'].includes(mode)?'Keep the pointer still.':'Move two more pixels right.','Release the button.','Undo with Ctrl+Z.','Redo with Ctrl+Shift+Z.'];
"""+s[s.index('let step='):]
 Path(file).write_text(s,encoding='utf8')
