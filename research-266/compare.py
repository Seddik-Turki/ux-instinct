from pathlib import Path
import sys,re,json
lab=Path.cwd()
sys.path.insert(0,str(lab.parent/'research-244'))
from preview import preview
from adapt import bind,tabs
import inspect_runs as obs
root=lab
def get(p):return p.read_text(encoding='utf8')
def build(page,base):
 apps=[];samples=[]
 for key in ('original','adjusted'):
  apps.append(bind(preview(lab/(key+'.html'))))
  samples.append({m:obs.present(obs.trial(key,m),m) for m in obs.modes})
 rows=[dict(id='save266',model='gpt-6.3-astra',label='Nightjar · Saving notes',task='Type Signal 419 in Chat. Open the notes tab and return to Chat. Send, then type Pine 826. Switch to Notes, edit the document and click Reopen. Check both the message and the new draft.',apps=apps,samples=samples)]
 s=get(root.parent/'research-58/review.template.html')
 s=s.replace('58-v1','266-'+page+'-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 266 · Saving notes · '+page).replace('round58.csv','round266-'+page+'.csv').replace('Skill on ','Adjustment on ')
 s=re.sub(r'<small>Both revisions.*?</small>','<small>The versions differ only in saving. Each preview simulates its own storage. The recorded test used two real tabs per app. Restart pair clears both previews.</small>',s)
 s=s.replace('</details>',get(Path.cwd()/'replay.html')+'</details>',1).replace('function load(){',get(Path.cwd()/'replay.js')+'\nfunction load(){\n step=0;drawSequence();')
 s=s.replace('</style>','#replay{max-width:660px;padding:14px;margin:10px 0;background:white;border:1px solid #cecfc9;border-radius:12px}#replay table{width:100%;table-layout:fixed;text-align:left;margin:12px 0;border-collapse:collapse}#replay td,#replay th{padding:8px 4px;overflow-wrap:anywhere;border-bottom:1px solid #ddd}#replay th:first-child{width:20%}#replay .changed{background:#ffefb9;color:#462e08;font-weight:bold}</style>',1)
 s=s.replace('f.isConnected&&f.offsetWidth&&f.offsetHeight','f.isConnected').replace('__RECORDS__',json.dumps(rows).replace('<',r'\u003c'))
 import sys
 sys.path.insert(0,str(root.parent/'research-257'))
 from responsive import responsive
 s=tabs(responsive(s))
 Path(page+'.html').write_text(s,encoding='utf8')
for page,base in [('Review','control')]:build(page,base)








