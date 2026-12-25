from pathlib import Path
import re
src=Path('../research-193')
assert not Path('freeze.json').exists()
for name in ['study.py','host.py','freeze.py','brief.txt','scout.py','common.py','frames.py','layout.py','sweep.py','costs.py','exercise.py','workflow.py','handoff.py','transfer.py','boundary.py','panel.py','preview.py','bridge.py','child-storage.js']:
 s=(src/name).read_text(encoding='utf8')
 if name=='host.py':
  s=s.replace('research-187','research-194').replace('2.17.39','2.17.40')
  s=re.sub('[0-9a-f]{64}','d581e9c60a8fbdf18dd6dc3ed120aa7ab5d487e1a32fd4d7680725169692b2d9',s)
 if name=='study.py':s=re.sub('(?m)^plan=.*$',"plan=[(k,m,'nudge') for k in tasks for m in models]",s)
 if name=='scout.py':s=s.replace('==8','==4')
 if name=='costs.py':s=s.replace('==8','==4').replace("('control','nudge')","('nudge',)")
 Path(name).write_text(s,encoding='utf8')
Path('selectors.json').write_text('{}')
Path('protocol.md').write_text('Development retest. Reuse round 193 controls and 2.17.39, generate four paired 2.17.40 builds with unchanged prompt and browser procedures. Freeze before retest. No quality retries or extra design skill. This prompt informed candidate routing so the result is not a generalization test.\n\n'+(src/'protocol.md').read_text().split('\n\n')[1])
