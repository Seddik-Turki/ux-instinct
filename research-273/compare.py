from pathlib import Path
import sys,json,re
lab=Path.cwd()
sys.path.insert(0,str(lab.parent/'research-270'))
from common import *
checks=read(lab/'measurements.json')
assert len(checks)==128
apps=[]
for name in ['original','adjusted']:
 f=lab/(name+'.html')
 assert sha(f.read_bytes())==read(f.with_suffix('.json'))['output']
 apps.append(render(get(f)))
rows=[dict(id='badge-273',label='Strata · Label placement',model='gpt-6.3-astra',task='Try Phone width. Watch badges 02 and 03 as you turn the gallery. Drag the planet close to another piece and click its badge. Can you match each number to its exhibit?',apps=apps)]
s=get(lab.parent/'research-58/review.template.html').replace('58-v1','273-Review-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 273 · Label placement').replace('round58.csv','round273.csv').replace('Skill on ','Repair on ')
s=re.sub(r'<small>Both revisions.*?</small>','<small>Both sides use the same museum. One changes badge placement. This pair is separate from the skill benchmark.</small>',s)
from responsive import responsive
s=responsive(s)
Path('Review.html').write_text(s.replace('__RECORDS__',json.dumps(rows).replace('<',r'\u003c')),encoding='utf8')
