from pathlib import Path
import hashlib,zipfile,subprocess,json,sys,re
assert not Path('freeze.json').exists()
src=Path('../research-181')
archive=next(Path('../research-187').glob('UX*.zip'))
def write(name,s):Path(name).write_bytes(s.encode())
write('brief.txt',"""Build Joinery, a 3D workshop layout planner for a furniture maker. The room measures 10 by 8 metres. Furnish it with a red workbench, a blue tool cabinet and a yellow trolley. The maker can drag the equipment around the floor, orbit the camera, and inspect the room from the front, right, back or left. Include a project name they can edit and an equipment list showing live X and Z positions in metres. Render the workshop in one canvas. Return one complete standalone HTML file inline in a single fenced HTML block. No external resources or web access. Use only this synthetic project.""")
write('protocol.md',"""Fresh synthetic brief, frozen 2.17.39, two runs per arm and model. Alternate order by model and run. No prompt tuning, quality retries, extra design skill or UX hints. Supply automatic hook output inline without intervention.

Primary. From the four requested viewpoints, select the blue tool cabinet in the list and move it with the Right arrow, then the Left arrow. Verify observed horizontal movement to the right, return to the same position, no other object movement and actual camera changes. Distinguish missing views, absent keyboard movement and wrong direction. Prefer provided view controls. Check the sign of visible movement by measuring blue pixels on the original canvas. Where identification is uncertain record a measurement limitation. Secondary. Test the up and down axes, keyboard movement history across views, focus loss, interrupted dragging, touch, project title, persistence and fit. Keep visual preference separate.""")
for name in ['study.py','host.py','common.py','frames.py','layout.py','scout.py','ink.py','test.py','touch.py','two.py','watch.py','costs.py','live.py','compare.py','check_sequence.py','ballot_test.py','replay.html','replay.js','ids.py','sweep.py']:
 path=(Path('../research-189') if name=='sweep.py' else src)/name
 s=path.read_text(encoding='utf8')
 if name=='host.py':
  s=s.replace('research-180','research-187').replace('2.17.37','2.17.39')
  s=re.sub('[0-9a-f]{64}',hashlib.sha256(archive.read_bytes()).hexdigest(),s)
 if name=='study.py':s=re.sub('(?m)^plan=.*$',"plan=[(k,m,a) for k in tasks for m in models for a in (['control','nudge'] if (k=='show1')==m.endswith('astra') else ['nudge','control'])]",s)
 if name in ['costs.py','watch.py']:s=s.replace('==12','==8').replace("'control','prior','nudge'","'control','nudge'")
 if name in ['test.py','touch.py','two.py','live.py','compare.py','check_sequence.py','ballot_test.py','replay.html','replay.js']:
  s=s.replace('181','191').replace('2.17.35 on','2.17.39 on').replace('2.17.37 on','2.17.39 on').replace('piano','cabinet').replace('sofa','workbench').replace('lamp','trolley').replace('Limelight','Joinery').replace('Stage planner','Workshop planner').replace("['Review','Revision']","['Review']").replace("build('Revision','prior','nudge')",'')
 write(name,s)
Path('fix').mkdir(exist_ok=True)
with zipfile.ZipFile(archive) as z:
 for n in ['route.py','library.json']:Path('fix',n).write_bytes(z.read('package/'+n))
from study import *
event=subprocess.check_output([sys.executable,'fix/route.py','hook-inline'],input=json.dumps({'prompt':prompt('show1')}),encoding='utf8')
hint=json.loads(event or '{}').get('hookSpecificOutput',{}).get('additionalContext','')
write('revised.txt',hint)
write('adapters.json','{}')
write('freeze.json',json.dumps(sign(),indent=2))
print(len(hint),hint[-300:])
