from pathlib import Path
import sys
lab=Path.cwd()
sys.path.insert(0,str(lab.parent/'research-219'))
from preview import *
rows=[]
for i,(study,copy,label,task) in enumerate([
 (218,'context','Orbit Hall · Arrow keys','Use Solo. Click the blue capsule itself, press Right, then Undo. Click empty floor and press Right again. Does the response match what you expected?'),
 (219,'accepted','Selvage · Offline messages','Turn on Offline mode. Send a short message, then type a second message without clicking. Reconnect. Check the draft and transcript separately.')]):
 original=lab.parent/f'research-{study}/outputs/show2-sol-nudge.html'
 patch=lab.parent/f'research-{study+4}'/(copy+'.html')
 assert sha(original.read_bytes())==read(original.with_suffix('.json'))['output']==read(patch.with_suffix('.json'))['source']
 assert sha(patch.read_bytes())==read(patch.with_suffix('.json'))['output']
 apps=[preview(f) if i else render(get(f)) for f in [original,patch]]
 rows.append(dict(id='test'+str(i+1),label=label,model='Local interaction experiment',task=task,apps=apps))
s=get(root.parent/'research-58/review.template.html')
s=s.replace('58-v1','224-Review-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 224 · Interaction experiments').replace('round58.csv','round224.csv').replace('Skill on ','Local change on ').replace('trial,model,skill','trial,model,adjustment')
s=re.sub(r'<small>Both revisions.*?</small>','<small>Two local experiments. Each pair starts from the same generated app. Choose Interaction only if you prefer. Preview data is temporary. These votes are separate from skill scores.</small>',s).replace('Show task after voting on design','Show interaction task')
Path('Review.html').write_text(s.replace('__RECORDS__',json.dumps(rows).replace('<',r'\u003c')),encoding='utf8')
