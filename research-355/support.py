from pathlib import Path
import shutil,json
old=Path('../research-350')
for n in (355,356):
 d=Path('../research-'+str(n))
 for k in 'common.py workflow.py geometry.py scout.py text_test.py send_paths.py boundaries.py abrupt.py remote.py child-storage.js preview.py responsive.py toolbar.js peer.js visual.js sandbox.py rotate.py oblique.py arrows.py interrupt.py short.py'.split():
  if not (d/k).exists():shutil.copyfile(old/k,d/k)
 for k,content in [('selectors.json','{}'),('allowed.json','[]'),('adapter.py','def adapt(f,s):return s\n')]:
  if not (d/k).exists():(d/k).write_text(content)
 s=(old/'frames.py').read_text()
 a=s.index(' allowed=[');b=s.index('\n',a)
 (d/'frames.py').write_text(s[:a]+' import pathlib,json\n allowed=json.loads(pathlib.Path(__file__).with_name("allowed.json").read_text(encoding="utf8"))'+s[b:])
 s=(old/'check.py').read_text().split('def describe')[0]
 (d/'check.py').write_text(s,encoding='utf8')

