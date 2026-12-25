from pathlib import Path
import sys,json,re
lab=Path.cwd()
sys.path.insert(0,str(lab.parent/'research-270'))
from common import *
checks=read(lab/'fit.json')
assert len(checks)==34
apps=[]
for name in ['original','adjusted']:
 f=lab/(name+'.html')
 assert sha(f.read_bytes())==read(f.with_suffix('.json'))['output']
 apps.append(render(get(f)))
rows=[dict(id='compass-276',label='Strata · Compass clearance',model='gpt-6.3-astra',task='Choose Split width, then expand A and B in turn. Read the drag instructions beside the compass. Try orbiting and changing views.',apps=apps)]
s=get(lab.parent/'research-58/review.template.html').replace('58-v1','276-Review-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 276 · Compass clearance').replace('round58.csv','round276.csv').replace('Skill on ','Repair on ')
s=re.sub(r'<small>Both revisions.*?</small>','<small>Both sides use the same museum. One changes how the instructions fit beside the compass. This pair is separate from the skill benchmark.</small>',s)
from responsive import responsive
s=responsive(s).replace('390px','600px').replace('798px','1218px').replace('390 pixels','600 pixels').replace('Phone width','Split width')
Path('Review.html').write_text(s.replace('__RECORDS__',json.dumps(rows).replace('<',r'\u003c')),encoding='utf8')
