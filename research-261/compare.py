from pathlib import Path
import sys,json,re
lab=Path.cwd()
sys.path.insert(0,str(lab.parent/'research-257'))
from common import *
checks=read(lab/'checks.json')
assert len(checks)==8
apps=[]
for name in ['original','repaired']:
 f=lab/(name+'.html')
 assert sha(f.read_bytes())==read(f.with_suffix('.json'))['output']
 apps.append(render(get(f)))
rows=[dict(id='shader-261',label='Footlights · Stage startup',model='gpt-6.3-astra',task='Check whether the stage is visible. Drag the blue staircase and inspect the coordinates. Switch to phone width and back.',apps=apps)]
s=get(lab.parent/'research-58/review.template.html').replace('58-v1','261-Review-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 261 · Stage startup').replace('round58.csv','round261.csv').replace('Skill on ','Repair on ')
s=re.sub(r'<small>Both revisions.*?</small>','<small>One generated app and a local shader repair. This pair is separate from the skill benchmark.</small>',s)
from responsive import responsive
s=responsive(s)
Path('Review.html').write_text(s.replace('__RECORDS__',json.dumps(rows).replace('<',r'\u003c')),encoding='utf8')
