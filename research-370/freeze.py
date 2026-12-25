from pathlib import Path
import zipfile,sys,json,subprocess,shutil
base=Path('../research-365')
assert not Path('freeze.json').exists()
for name in ['brief.txt','study.py','common.py','frames.py','workflow.py','geometry.py','oblique.py','scene.py','rotate.py','scout.py','inspect_apps.py','summary.py','adapter.py','arrows.py','check.py','boundaries.py','send_paths.py','text_test.py','abrupt.py','saved.py','preview.py','responsive.py','sandbox.py','allFull.py','child-storage.js','peer.js','toolbar.js','visual.js','visual.html']:
 shutil.copyfile(base/name,name)
for name in ['compare','audit','ballot_test','live_tab','steps_test','watch','plans','measure','launch','host']:
 s=(base/(name+'.py')).read_text(encoding='utf8').replace('365','370')
 if name=='host':s=s.replace('364/UX-Instinct-v2.17.92','368/UX-Instinct-v2.17.93').replace('2aa5efd8369d66ad335b2f4e48b2e6761ef774f55adaecfd2af9ea6ec5ee9935','361e5d749d42a132eeaa2050b10aa4ccc2eac7a097cb1bdb5ed6dfa88dc219c9')
 if name=='launch':s=s.replace("for a in [first,'control' if first=='nudge' else 'nudge']:","for a in ['nudge']:")
 if name=='measure':s=s.replace('len(seen)<8','len(seen)<4').replace('   for n,c in cfg.items():','   for n,c in cfg.items():\n    if not n.endswith("-nudge"):continue')
 if name=='watch':s=s.replace("glob('*.json')","glob('*-nudge.json')").replace('len(seen)<8','len(seen)<4')
 if name=='plans':s=s.replace("glob('*.768')","glob('*-nudge.768')").replace('len(seen)<8','len(seen)<4')
 if name=='compare':s=s.replace('Round 370 · Foldline','Round 370 · Foldline follow-up')
 Path(name+'.py').write_text(s,encoding='utf8')
from study import *
Path('fix').mkdir()
with zipfile.ZipFile(archive) as z:
 for name in ['route.py','library.json']:Path('fix',name).write_bytes(z.read('package/'+name))
event=subprocess.check_output([sys.executable,'fix/route.py','hook-inline'],input=json.dumps(dict(prompt=prompt('show1'))),encoding='utf8')
hint=json.loads(event or '{}').get('hookSpecificOutput',{}).get('additionalContext','')
Path('revised.txt').write_text(hint,encoding='utf8')
assert hint==get(base/'revised.txt').strip().replace('Unwrap signed angle deltas.','Unwrap signed angle deltas. At stops clamp pose, keep raw drag total.')
for name,val in [('allowed',[]),('selectors',{}),('freeze',sign())]:Path(name+'.json').write_text(json.dumps(val,indent=2))
Path('reuse.py').write_text(Path('../research-359/reuse.py').read_text().replace('356','365'))
print(len(hint),sha(guide))
