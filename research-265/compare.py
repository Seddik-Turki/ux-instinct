from inspect_runs import *
import re
root=Path.cwd()
def get(p):return p.read_text(encoding='utf8')
def build(page,base):
 rows=[]
 for n,title in [(234,'Floret'),(244,'Nightjar')]:
  data=read(Path(f'../research-249/previews-{n}.json'))
  for i in range(4):
   name='show'+str(1+i//2)+'-'+('astra' if i%2==0 else 'sol')
   apps=[];sequences=[]
   for arm in ['control','nudge']:
    key=name+'-'+arm
    m,html=data[key]
    apps.append(html)
    sequences.append({mode:present(trial(n,key,mode)) for mode in modes})
   task='Send Signal 419, then type Pine 826 without sending. Use Reopen to check what survived. The replay adds a separate tab that saves notes after the send.'
   rows.append(dict(id=f'outbox{n}-'+name+'-control-nudge',model=m,label=title+' · Pair '+str(i+1),task=task,apps=apps,samples=sequences))
 s=get(root.parent/'research-58/review.template.html')
 s=s.replace('58-v1','265-'+page+'-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 265 · Send then save · '+page).replace('round58.csv','round265-'+page+'.csv').replace('Skill on ','Skill on ')
 s=re.sub(r'<small>Both revisions.*?</small>','<small>Rate design first. Each preview simulates its own storage. The recorded test used two real tabs per app. Restart pair clears both previews.</small>',s)
 s=s.replace('</details>',get(Path.cwd()/'replay.html')+'</details>',1).replace('function load(){',get(Path.cwd()/'replay.js')+'\nfunction load(){\n step=0;drawSequence();')
 s=s.replace('</style>','#replay{max-width:660px;padding:14px;margin:10px 0;background:white;border:1px solid #cecfc9;border-radius:12px}#replay table{width:100%;table-layout:fixed;text-align:left;margin:12px 0;border-collapse:collapse}#replay td,#replay th{padding:8px 4px;overflow-wrap:anywhere;border-bottom:1px solid #ddd}#replay th:first-child{width:20%}#replay .changed{background:#ffefb9;color:#462e08;font-weight:bold}</style>',1)
 s=s.replace('f.isConnected&&f.offsetWidth&&f.offsetHeight','f.isConnected').replace('__RECORDS__',json.dumps(rows).replace('<',r'\u003c'))
 import sys
 sys.path.insert(0,str(root.parent/'research-257'))
 from responsive import responsive
 s=responsive(s)
 Path(page+'.html').write_text(s,encoding='utf8')
for page,base in [('Review','control')]:build(page,base)








