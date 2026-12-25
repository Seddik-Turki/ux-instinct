from pathlib import Path
import sys
lab=Path.cwd()
sys.path.insert(0,str(lab.parent/'research-226'))
from preview import *
rows=[]
for i,(key,title,task) in enumerate([
 ('show1-astra-control','Typing after Send','Go offline. Click Send, then immediately type the next sentence without clicking. Where did it go?'),
 ('show1-sol-control','A private draft','Type a draft. Switch projects and come back. Use Reopen on each side and check the draft again.'),
 ('show2-sol-control','Opening a project','Try to switch projects. Inspect the waveform and open the sound brief.')]):
 f=out/(key+'.html')
 fixed=lab/f.name
 if i==2:
  raw=get(f)
  token='Math.exp(-(distance / spread) ** 2)'
  assert raw.count(token)==1
  fixed.write_bytes(raw.replace(token,'Math.exp(-((distance / spread) ** 2))').encode())
  fixed.with_suffix('.json').write_text(json.dumps(dict(source=matches(f)['output'],output=sha(fixed.read_bytes()))))
 data=read(fixed.with_suffix('.json'))
 assert data['source']==matches(f)['output'] and sha(fixed.read_bytes())==data['output']
 rows.append(dict(id='test'+str(i+1),label=title,model='Local interaction experiment',task=task,apps=[preview(f),preview(fixed)]))
s=get(root.parent/'research-58/review.template.html')
s=s.replace('58-v1','230-Review-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 230 · Foley').replace('round58.csv','round230.csv').replace('Skill on ','Local change on ').replace('trial,model,skill','trial,model,adjustment')
s=re.sub(r'<small>Both revisions.*?</small>','<small>Each comparison changes one behavior in the same generated app. These votes are separate from the benchmark. Use Solo for more room.</small>',s).replace('Show task after voting on design','Show interaction task')
Path('Review.html').write_text(s.replace('__RECORDS__',json.dumps(rows).replace('<',r'\u003c')),encoding='utf8')

