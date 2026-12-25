from preview import *
from exercise import marker,draft
def samples(f):
 results={}
 for method in ['native','history']:
  r=read(f.with_suffix('.'+method))
  assert not r.get('errors') and not r.get('issue')
  initial=[marker+r['initial'][0],draft]
  states=[initial]+[r[('' if method=='native' else 'after')+str(i)] for i in range(4)]
  results[method]=[[a[:24].strip()+'…',b] for a,b in states]
 return results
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
    expected='' if arm=='control' else get((root.parent/'research-119' if arm=='prior' else root)/'revised.txt').strip()
    assert meta['hint']==expected
    apps.append(preview(f))
    sequences.append(samples(f))
   task='In the live apps edit notes, then type an unsent message. Return to notes and undo once. Which field changed? Try redo. Switch episodes and come back. Use Reopen to check both fields. Go offline, send the draft and write a new one. Reconnect twice.'
   rows.append(dict(id=name+'-'+base+'-nudge',model=m,label='Folklore · '+str(len(rows)+1),task=task,apps=apps,samples=sequences))
 s=get(root.parent/'research-58/review.template.html')
 s=s.replace('58-v1','121-'+page+'-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 121 · Folklore · '+page).replace('round58.csv','round121-'+page+'.csv').replace('Skill on ','2.17.20 on ')
 s=re.sub(r'<small>Both revisions.*?</small>','<small>Rate design first. Expand the task for the recorded undo test. Reopen restores one panel’s saved data. Restart pair clears both panels. Some previews use a compatibility adapter for nested fields.</small>',s)
 s=s.replace('</details>',get(root/'replay.html')+'</details>',1).replace('function load(){',get(root/'replay.js')+'\nfunction load(){\n step=0;drawSequence();')
 s=s.replace('</style>','#replay{max-width:660px;padding:14px;margin:10px 0;background:white;border:1px solid #cecfc9;border-radius:12px}#replay table{width:100%;table-layout:fixed;text-align:left;margin:12px 0;border-collapse:collapse}#replay td,#replay th{padding:8px 4px;overflow-wrap:anywhere;border-bottom:1px solid #ddd}#replay th:first-child{width:20%}#replay .changed{background:#ffefb9;color:#462e08;font-weight:bold}</style>',1)
 s=s.replace('f.isConnected&&f.offsetWidth&&f.offsetHeight','f.isConnected').replace('__RECORDS__',json.dumps(rows).replace('<',r'\u003c'))
 Path(page+'.html').write_text(s,encoding='utf8')
for page,base in [('Review','control'),('Revision','prior')]:build(page,base)

