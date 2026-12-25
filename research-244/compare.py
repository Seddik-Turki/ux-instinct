from transfer import *
from bilingual import recorded
import sys

from preview import *
from exercise import marker,draft
from samples import samples
def build(page,base):
 rows=[]
 for k in tasks:
  for m in models:
   apps=[];sequences=[];captures=[]
   name=k+'-'+m.split('-')[-1]
   for arm in [base,'nudge']:
    f=out/(name+'-'+arm+'.html')
    meta=matches(f)
    assert meta['model']==m and meta['arm']==('nudge' if arm=='prior' else arm)
    expected='' if arm=='control' else get((root.parent/'research-186' if arm=='prior' else root)/'revised.txt').strip()
    assert meta['hint']==expected
    apps.append(preview(f))
    captures.append(recorded(f.stem,meta["output"]))
    sequences.append(samples(f))
   task='Type Signal 419 into the chat, undo it, edit the notes and save where offered. Return to chat and redo. Go offline, click Send and type another sentence immediately. Check its first letter. Then start a chat draft in Tidelands with Amber 715. Switch to Glasshouse, type Violet 826 and try Undo twice, then Redo twice. Return to Tidelands and check both drafts after reopening. Try the same in the episode notes. Use Save where provided.'
   rows.append(dict(id=name+'-'+base+'-nudge',model=m,label='Nightjar · Podcast desk · '+str(len(rows)+1),task=task,apps=apps,samples=sequences,captures=captures))
 s=get(root.parent/'research-58/review.template.html')
 s=s.replace('58-v1','244-'+page+'-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 244 · Nightjar · Podcast desk · '+page).replace('round58.csv','round244-'+page+'.csv').replace('Skill on ','2.17.55 on ')
 s=re.sub(r'<small>Both revisions.*?</small>','<small>Rate design first. Previews simulate storage and communication between editors. Focus can differ here. Recorded tests use original files. Native Undo may differ. Recorded tests use two projects in one tab and reopen the original app. Reopen simulates a fresh tab on one side. Restart pair clears both panels.</small>',s)
 s=s.replace('</details>',get(Path.cwd()/'replay.html').replace('leave it unchanged','leave them unchanged')+get(Path.cwd()/'pictures.html')+'</details>',1).replace('function load(){',get(Path.cwd()/'pictures.js')+'\n'+get(Path.cwd()/'replay.js')+'\nfunction load(){\n step=0;drawSequence();showCaptures();')
 s=s.replace('</style>','#replay{max-width:660px;padding:14px;margin:10px 0;background:white;border:1px solid #cecfc9;border-radius:12px}#replay table{width:100%;table-layout:fixed;text-align:left;margin:12px 0;border-collapse:collapse}#replay td,#replay th{padding:8px 4px;overflow-wrap:anywhere;border-bottom:1px solid #ddd}#replay th:first-child{width:20%}#replay .changed{background:#ffefb9;color:#462e08;font-weight:bold}</style>',1)
 s=s.replace('f.isConnected&&f.offsetWidth&&f.offsetHeight','f.isConnected').replace('__RECORDS__',json.dumps(rows).replace('<',r'\u003c'))
 Path(page+'.html').write_text(s,encoding='utf8')
for page,base in [('Review','control')]:build(page,base)








