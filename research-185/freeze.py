from pathlib import Path
import hashlib,zipfile,subprocess,json,sys,shutil,re
assert not Path('freeze.json').exists()
src=Path('../research-173')
archive=next(Path('../research-184').glob('UX*.zip'))
def write(name,s):Path(name).write_bytes(s.encode())
shutil.copyfile(src/'brief.txt','brief.txt')
write('protocol.md',"""Waxwing conflict development retest. Same brief as 173. Four builds with 2.17.38 and automatic inline hook, two per model. Compare by model and run to the original controls and 2.17.34. This comparison includes intervening changes to reorder guidance. It cannot isolate one sentence. No design skill, additional UX hints or quality retries.

Primary. After a concurrent edit during IME composition, cancel must recover the newer draft after closing both tabs, and confirmation must allow retrieval of both versions using visible controls after reopening. Check both with a second run. Require no preedit sampled in storage and no sends. Record mere storage separately. Repeat study 183 with the same closing order. Secondary. Check post-send typing, isolated editor history, keyboard reorder, offline delivery and visual fit. Keep preference blind.""")
for name in ['study.py','host.py','common.py','frames.py','exercise.py','workflow.py','preview.py','bridge.py','child-storage.js','layout.py','inspect_ui.py','keytrace.py','chat_history.py','interleave.py','keyboard_move.py','interrupt.py','costs.py','rundown.py','boundary.py','continuity.py','queued.py','probes.py','editor_fit.py','small.py']:
 s=(src/name).read_text(encoding='utf8')
 if name=='host.py':
  s=s.replace('research-172','research-184').replace('2.17.34','2.17.38')
  s=re.sub('[0-9a-f]{64}',hashlib.sha256(archive.read_bytes()).hexdigest(),s)
 if name=='study.py':s=re.sub('(?m)^plan=.*$',"plan=[(k,m,'nudge') for k in tasks for m in models]",s)
 write(name,s)
Path('fix').mkdir(exist_ok=True)
with zipfile.ZipFile(archive) as z:
 for n in ['route.py','library.json']:Path('fix',n).write_bytes(z.read('package/'+n))
from study import *
event=subprocess.check_output([sys.executable,'fix/route.py','hook-inline'],input=json.dumps({'prompt':prompt('show1')}),encoding='utf8')
hint=json.loads(event or '{}').get('hookSpecificOutput',{}).get('additionalContext','')
assert hint==get(archive.parent/'revised.txt').strip()
write('revised.txt',hint)
write('selectors.json',get(src/'selectors.json').replace('nudge','prior'))
for f in (src/'outputs').glob('show*'):
 if f.suffix not in ['.html','.json','.layout']:continue
 dest=out/f.name.replace('nudge','prior')
 shutil.copyfile(f,dest)
 assert sha(dest.read_bytes())==sha(f.read_bytes())
write('freeze.json',json.dumps(sign(),indent=2))
print(len(hint),plan)
