from transfer import *
import sys

from preview import *
from exercise import marker,draft
from samples import samples
def build(page,base):
 rows=[]
 for k in tasks:
  for m in models:
   apps=[];sequences=[]
   name=k+'-'+m.split('-')[-1]
   for arm in [base,'nudge']:
    f=out/(name+'-'+arm+'.html')
    meta=matches(f)
    assert meta['model']==m and meta['arm']==('nudge' if arm=='prior' else arm)
    expected='' if arm=='control' else get((root.parent/'research-186' if arm=='prior' else root)/'revised.txt').strip()
    assert meta['hint']==expected
    apps.append(preview(f))
    sequences.append(samples(f))
   task='Go offline, click Send and type another sentence immediately. Check its first letter. Then start a chat draft in Lanterns with Amber 715. Switch to Paper Moon, type Violet 826 and try Undo twice, then Redo twice. Return to Lanterns and check both drafts after reopening. Try the same in the synopses. Use Save where provided.'
   rows.append(dict(id=name+'-'+base+'-nudge',model=m,label='Playbill Lane · Production desk · '+str(len(rows)+1),task=task,apps=apps,samples=sequences))
 s=get(root.parent/'research-58/review.template.html')
 s=s.replace('58-v1','206-'+page+'-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 206 · Playbill Lane · Production desk · '+page).replace('round58.csv','round206-'+page+'.csv').replace('Skill on ','2.17.44 on ')
 s=re.sub(r'<small>Both revisions.*?</small>','<small>Rate design first. Previews simulate storage and communication between editors. Focus can differ here. Recorded tests use original files. Native Undo may differ. Recorded tests use two shows in one tab and reopen the original app. Reopen simulates a fresh tab on one side. Restart pair clears both panels.</small>',s)
 s=s.replace('</details>',get(Path.cwd()/'replay.html')+'</details>',1).replace('function load(){',get(Path.cwd()/'replay.js')+'\nfunction load(){\n step=0;drawSequence();')
 s=s.replace('</style>','#replay{max-width:660px;padding:14px;margin:10px 0;background:white;border:1px solid #cecfc9;border-radius:12px}#replay table{width:100%;table-layout:fixed;text-align:left;margin:12px 0;border-collapse:collapse}#replay td,#replay th{padding:8px 4px;overflow-wrap:anywhere;border-bottom:1px solid #ddd}#replay th:first-child{width:20%}#replay .changed{background:#ffefb9;color:#462e08;font-weight:bold}</style>',1)
 s=s.replace('f.isConnected&&f.offsetWidth&&f.offsetHeight','f.isConnected').replace('__RECORDS__',json.dumps(rows).replace('<',r'\u003c'))
 Path(page+'.html').write_text(s,encoding='utf8')
for page,base in [('Review','control')]:build(page,base)








