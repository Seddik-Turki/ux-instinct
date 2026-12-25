from pathlib import Path
import json,sys,subprocess,shutil
p=Path('../research-359')
for f in ['study.py','common.py','inspect_apps.py','scout.py','summary.py','workflow.py','geometry.py','rotate.py','scene.py','preview.py','adapter.py','child-storage.js','peer.js','toolbar.js','responsive.py','sandbox.py','send_paths.py','text_test.py','abrupt.py','boundaries.py','saved.py','check.py','arrows.py','oblique.py','allFull.py']:
 if (p/f).exists():shutil.copyfile(p/f,f)
src=(p/'host.py').read_text(encoding='utf8').replace('358/UX-Instinct-v2.17.90','364/UX-Instinct-v2.17.92').replace('c16b020eda0c3e18fe64974f3b537fcd95b0735eca9f5383488b86f1aceba32a','2aa5efd8369d66ad335b2f4e48b2e6761ef774f55adaecfd2af9ea6ec5ee9935')
Path('host.py').write_text(src,encoding='utf8')
Path('fix').mkdir()
for f in ['route.py','library.json']:shutil.copyfile(Path('../research-364/release/package')/f,Path('fix')/f)
from study import *
event=subprocess.check_output([sys.executable,'fix/route.py','hook-inline'],input=json.dumps(dict(prompt=prompt('show1'))),encoding='utf8')
hint=json.loads(event or '{}').get('hookSpecificOutput',{}).get('additionalContext','')
Path('revised.txt').write_text(hint,encoding='utf8')
for name,val in [('allowed',[]),('selectors',{}),('freeze',sign())]:Path(name+'.json').write_text(json.dumps(val,indent=2))
print(len(hint),'projected axle' in hint)
s=Path('../research-355/both.py').read_text().replace('[355,356] if repeat==1 else [356,355]','[365]')
Path('launch.py').write_text(s)
