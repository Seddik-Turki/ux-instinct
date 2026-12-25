from pathlib import Path
import sys,json,subprocess,zipfile
assert not Path('freeze.json').exists()
src=Path('../research-185')
def write(name,s):Path(name).write_bytes(s.encode())
write('brief.txt',"""Build Marquee, the programming office for a short film festival. There are three screenings called Night Bus, Side Streets and Wild Water. Give each screening original poster artwork, a venue, a date and time, and a programme of films with titles, directors and runtimes. The programmer can change the order of the films, edit the programme essay and chat with the projectionist for each screening. Include an offline switch and a message outbox. Populate the programmes, essays and conversations with realistic material. Use localStorage as the simulated backend. Return one complete standalone HTML file inline in a single fenced HTML block. No external resources or web access. Use only this synthetic project.""")
write('protocol.md',"""New synthetic application with the same workflow as study 185. Lock the brief and use the frozen 2.17.38 release before examining activation. Two runs each per arm for Astra 6.3 and Sol 6.2. Alternate order by model and run. No extra design skill or quality retries. Supply the hook output automatically inline even if empty.

Primary. Open the first screening twice. While composing Japanese text in the first tab, replace the chat draft in the second. On cancellation recover the newer message. On confirmation offer both edits through the interface after closing tab two then tab one and reopening. Verify no sends or sampled unfinished text in storage. Run twice in fresh contexts. Require both successes. Record any alternate interaction beyond standard selects separately. Secondary. Check independent history, keyboard reorder, offline delivery, responsive fit and visual preference. No model receives the test procedures.""")
for f in src.glob('*'):
 if f.suffix not in ['.py','.js','.html'] or f.stem in ['freeze','prepare','historical','mobile','Revision','Review']:continue
 s=f.read_text(encoding='utf8')
 if f.stem=='study':s=s.replace("plan=[(k,m,'nudge') for k in tasks for m in models]","plan=[(k,m,a) for k in tasks for m in models for a in (['control','nudge'] if (k=='show1')==m.endswith('astra') else ['nudge','control'])]")
 if f.stem=='watch':s=s.replace('*nudge.json','show*.json').replace('len(files)==4','len(files)==8')
 if f.stem=='inspect_ui':s=s.replace('show*nudge.html','show*.html')
 if f.stem in ['compare','report','live','check_sequence','ballot_test','costs']:
  s=s.replace('185','186').replace('Waxwing','Marquee').replace('Glass Harbor','Night Bus').replace('albums','screenings').replace("['Review','Revision']","['Review']").replace("[('Review','control'),('Revision','prior')]","[('Review','control')]").replace('==352','==176').replace('==12','==8').replace("'control','prior','nudge'","'control','nudge'").replace(' | 2.17.34 |',' |').replace('|---|---:|---:|---:|','|---|---:|---:|').replace(' · [Earlier vs revised](http://127.0.0.1:48731/186/Revision)','').replace("(arm!='nudge' or a['alternate'])","a['alternate']").replace("if name=='show1-astra-nudge':","if cfg[name].get('mobileChat'):")
 write(f.name,s)
from study import *
Path('fix').mkdir(exist_ok=True)
Path('repeat').mkdir(exist_ok=True)
with zipfile.ZipFile(archive) as z:
 for n in ['route.py','library.json']:Path('fix',n).write_bytes(z.read('package/'+n))
event=subprocess.check_output([sys.executable,'fix/route.py','hook-inline'],input=json.dumps({'prompt':prompt('show1')}),encoding='utf8')
hint=json.loads(event or '{}').get('hookSpecificOutput',{}).get('additionalContext','')
write('revised.txt',hint)
write('selectors.json','{}')
write('freeze.json',json.dumps(sign(),indent=2))
print(len(hint),'both drafts selectable' in hint,plan)
