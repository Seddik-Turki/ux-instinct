from pathlib import Path
import re
src=Path('../research-173')
for name in ['compare','check_sequence','ballot_test','live']:
 s=(src/(name+'.py')).read_text(encoding='utf8').replace('173','182')
 if name!='ballot_test':s="import sys\nsys.path.append('../research-173')\n"+s
 if name=='compare':
  s=s.replace("get(root/'replay.","get(Path.cwd()/'replay.").replace('The replay shows recorded edits, queued messages and typing after Send.', 'Replay shows the end of the field and whether unfinished text was found in local storage at each measured point.').replace("task='In Glass Harbor,","task='In Glass Harbor, try confirming or cancelling text with your input method. Reopen the app. Then")
 if name=='check_sequence':
  s=re.sub(r'for mode in \[.*?\]:',"for mode in ['chatconfirm','chatcancel','notesconfirm','notescancel']:",s).replace('==960','==256').replace("mode=='edge'","mode=='chatconfirm'")
 Path(name+'.py').write_text(s,encoding='utf8')
