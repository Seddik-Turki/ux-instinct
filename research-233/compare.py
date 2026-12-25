from pathlib import Path
import sys
lab=Path.cwd()
sys.path.insert(0,str(lab.parent/'research-232'))
from preview import *
src=out/'show1-astra-nudge.html'
fixed=lab/'editor.html'
meta=read(lab/'editor.json')
assert matches(src)['output']==meta['source'] and sha(fixed.read_bytes())==meta['output']
rows=[dict(id='init1',label='Foley · Editor startup',model='Local syntax diagnostic',task='Select a project and type a draft. Switch back and test Undo. Try editing the sound brief too.',apps=[preview(src),preview(fixed)])]
s=get(root.parent/'research-58/review.template.html')
s=s.replace('58-v1','233-Review-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 233 Â· Foley').replace('round58.csv','round233.csv').replace('Skill on ','Local change on ').replace('trial,model,skill','trial,model,adjustment')
s=re.sub(r'<small>Both revisions.*?</small>','<small>One side has a single syntax correction to the editor function. These votes are separate from the benchmark. Use Solo for more room.</small>',s).replace('Show task after voting on design','Show interaction task')
Path('Review.html').write_text(s.replace('__RECORDS__',json.dumps(rows).replace('<',r'\u003c')),encoding='utf8')

