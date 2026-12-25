from pathlib import Path
import sys,json,re
lab=Path.cwd()
sys.path.insert(0,str(lab.parent/'research-264'))
from common import *
checks=read(lab/'keys.json')
assert len(checks)==10
apps=[]
for name in ['original','adjusted']:
 f=lab/(name+'.html')
 assert sha(f.read_bytes())==read(f.with_suffix('.json'))['output']
 apps.append(render(get(f)))
rows=[dict(id='focus-267',label='Showroom · Keyboard focus',model='gpt-6.3-astra',task='Click the room name. Tab to the blue armchair card without clicking it, press Right and watch which coordinates change. Then click the armchair, click Front and press Right again.',apps=apps)]
s=get(lab.parent/'research-58/review.template.html').replace('58-v1','267-Review-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 267 · Keyboard focus').replace('round58.csv','round267.csv').replace('Skill on ','Repair on ')
s=re.sub(r'<small>Both revisions.*?</small>','<small>One generated app and a local keyboard adjustment. This pair is separate from the skill benchmark.</small>',s)
from responsive import responsive
s=responsive(s)
Path('Review.html').write_text(s.replace('__RECORDS__',json.dumps(rows).replace('<',r'\u003c')),encoding='utf8')
