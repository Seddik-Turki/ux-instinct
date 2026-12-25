from pathlib import Path
import sys
lab=Path.cwd()
sys.path.insert(0,str(lab.parent/'research-244'))
from workflow import *
name='show1-astra-control'
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for n,scenarios in [(265,['online','offline']),(258,['clear','replace']),(251,['idle','chat'])]:
  suite=(lab.parent/f'research-{n}'/'run.py').read_text()
  scope=dict(globals())
  exec(suite[suite.index('def test('):suite.index('if __name__')],scope)
  scope['second']='Pine 826'
  for mode in scenarios:
   for stem in ['original','adjusted']:
    f=lab/(stem+'.html')
    dest=f.with_suffix('.'+mode)
    if dest.exists():continue
    with application(b,f,1280) as (tab,errors):
     r=dict(source=sha(f.read_bytes()),errors=errors)
     scope['test'](tab,name,r,mode==scenarios[1])
     assert not errors and r['setup']
     dest.write_text(json.dumps(r))
     print(stem,mode,r.get('pass',r.get('both')),flush=True)
 b.close()
