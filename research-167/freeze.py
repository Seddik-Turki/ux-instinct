from pathlib import Path
import hashlib,zipfile,subprocess,json,sys,shutil
assert not Path('freeze.json').exists()
src=Path('../research-163')
archive=next(Path('../research-160').glob('UX*.zip'))
def write(name,s):Path(name).write_bytes(s.encode())
write('brief.txt',"Build Airshift, a production console for an independent radio station. Today's lineup has three shows called Dawn Patrol, B Side and Night Bus. For each show producers revise the presenter script and chat with the sound engineer. Give each show its own on-air time, original cover art, filled-in script, conversation and running order with timed segments. Producers can rearrange segments. Include a connection switch for working offline and a message outbox. Use localStorage as the simulated backend. Return one complete standalone HTML file inline in a single fenced HTML block. No external resources or web access. Use only this synthetic project.")
write('protocol.md',"""Airshift is a fresh synthetic production brief. Use frozen UX Instinct 2.17.32 and fresh unassisted builds. Run twice per condition on Astra 6.3 and Sol 6.2 at medium reasoning, paired by run and model. No additional design skill or quality retries. The response from the automatic local hook is supplied inline, including an empty response if it misses. Do not change prompts after checking routing. No assessment of independent discovery.

Primary outcome matches study 163. Save a script change with an unsent draft, reopen with both fields, preserve independent changes across tabs, queue and deliver once with a later draft, survive offline close and reconnect with intentional repeats, keep chat history safe after Send with shortcut and browser undo and continue typing after clicking Send online and offline. Secondary measures include immediate typing, changing focus, variable undo granularity, same-draft conflicts, fit and preservation of edits during a running order change. Keep visual preference separate. Use original files for measurements. No access to other projects.""")
for f in src.iterdir():
 if f.suffix not in ('.py','.js','.html') or f.stem in ['freeze','Review','Revision','extra_checks','retry']:continue
 s=f.read_text(encoding='utf8')
 if f.stem=='study':s=s.replace("  if args[2]!='nudge':continue","")
 if f.stem=='watch':s=s.replace('len(files)==12','len(files)==8')
 if f.stem in ['compare','live','verified','check_sequence','report','ballot_test','typecheck']:
  s=s.replace('163','167').replace("['Review','Revision']","['Review']").replace("[('Review','control'),('Revision','prior')]","[('Review','control')]")
 if f.stem in ['compare','report','replay']:
  for a,b in [('Plinth','Airshift'),('Paper Orbit','Dawn Patrol'),('Signal Loom','B Side'),('wall label','script'),('Wall label','Script'),('the label','the script'),('a label','a script'),('label and','script and'),('Label history','Script history'),('Undo label','Undo script'),('Redo label','Redo script'),('Choose label','Choose script'),('exhibits','shows'),('exhibit','show'),('Loom','B Side'),('Orbit','Dawn')]:s=s.replace(a,b)
 if f.stem=='report':
  s=s.replace("['control','prior','nudge']","['control','nudge']").replace('Without | 2.17.30 | 2.17.32 |','Without | 2.17.32 |').replace('|---|---:|---:|---:|','|---|---:|---:|').replace('==1280','==640').replace('[Previous vs revised](http://127.0.0.1:48731/167/Revision) · ','').replace('Exhibition desk','Radio production')
 if f.stem=='check_sequence':s=s.replace('==1280','==640')
 write(f.name,s)
Path('fix').mkdir(exist_ok=True)
with zipfile.ZipFile(archive) as z:
 for n in ['route.py','library.json']:Path('fix',n).write_bytes(z.read('package/'+n))
from study import *
event=subprocess.check_output([sys.executable,'fix/route.py','hook-inline'],input=json.dumps({'prompt':prompt('show1')}),encoding='utf8')
hint=json.loads(event or '{}').get('hookSpecificOutput',{}).get('additionalContext','')
write('revised.txt',hint)
write('freeze.json',json.dumps(sign(),indent=2))
write('selectors.json','{}')
print(len(hint),hint)
