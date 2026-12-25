from pathlib import Path
import hashlib,zipfile,subprocess,json,sys
assert not Path('freeze.json').exists()
src=Path('../research-173')
archive=next(Path('../research-174').glob('UX*.zip'))
def write(name,s):Path(name).write_bytes(s.encode())
write('brief.txt',"""Build Limelight, a 3D stage planner for a small theatre. The stage is 10 metres wide and 6 metres deep. The set contains a red sofa, a blue piano and a yellow lamp. The director can drag these props around the stage, change the production title and view the set from the audience or from above. Show the props with their live X and Z positions in metres in a cast list. Render the scene in one canvas. Return one complete standalone HTML file inline in a single fenced HTML block. No external resources or web access. Use only this synthetic project.""")
write('protocol.md',"""Fresh brief with no shortcut, undo, focus or visual styling hints. Freeze before checking activation. Automatic inline hook, same settings and prompt, no extra design skill or quality retries. Two runs per model and arm, balanced order. Test original apps offline in Edge. Compare human design votes separately.

Primary sequence. Select the piano from the list. Hold Right for five keydowns and release. Change view to overhead, select the sofa and tap Right. Undo twice, then redo twice. The first undo should restore the sofa only, the second should restore the piano. Redo should replay both in order. Require distinct movements, no unrelated lamp changes, multiple increments on hold, a working view switch and exact restoration. Repeat without a view switch. Secondary tests cover drag accuracy, cancellation, keyboard focus, title editing, reloading and layout. Record unsupported interactions and harness failures separately.""")
for name in ['study.py','host.py','common.py','frames.py','costs.py','layout.py','inspect_ui.py']:
 s=(src/name).read_text(encoding='utf8')
 if name=='host.py':
  import re
  s=s.replace('research-172','research-174').replace('2.17.34','2.17.35')
  s=re.sub('[0-9a-f]{64}',hashlib.sha256(archive.read_bytes()).hexdigest(),s)
 write(name,s)
Path('fix').mkdir()
with zipfile.ZipFile(archive) as z:
 for n in ['route.py','library.json']:Path('fix',n).write_bytes(z.read('package/'+n))
from study import *
event=subprocess.check_output([sys.executable,'fix/route.py','hook-inline'],input=json.dumps({'prompt':prompt('show1')}),encoding='utf8')
hint=json.loads(event or '{}').get('hookSpecificOutput',{}).get('additionalContext','')
write('revised.txt',hint)
write('freeze.json',json.dumps(sign(),indent=2))
print(len(hint),hint)
