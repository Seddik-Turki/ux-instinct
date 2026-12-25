import sys
sys.path.append('../research-181')
from samples import *
def build(page,base,new):
 rows=[]
 for k in tasks:
  for model in models:
   name=k+'-'+model.split('-')[-1]
   apps=[]
   for arm in [base,new]:
    f=out/(name+'-'+arm+'.html')
    meta=matches(f)
    hint='' if arm=='control' else get((root if arm=='nudge' else root.parent/'research-177')/'revised.txt').strip()
    assert meta['hint']==hint
    code=render(get(f))

    apps.append(code)
   task='Select the blue piano. Tap Right four times, then Left four times. Try Up and Down. Switch to overhead and repeat. Does the piano move in the direction of the key and come back to its starting point?'
   rows.append(dict(id=name+'-'+base+'-'+new,model=model,label='Limelight · Stage planner · '+str(len(rows)+1),apps=apps,task=task,samples=[samples(out/(name+"-"+a+".html")) for a in [base,new]]))
 s=get(root.parent/'research-58/review.template.html')
 s=s.replace('58-v1','190-'+page+'-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 190 · Limelight · Stage planner · '+page).replace('round58.csv','round190-'+page+'.csv').replace('Skill on ',('Frozen on ' if new=='guided' else '2.17.37 on ')).replace('trial,model,skill','trial,model,comparison')
 s=re.sub(r'<small>Both revisions.*?</small>','<small>Judge the design first. In Solo, try the arrow keys on a selected object. Recorded results show screen movement and world coordinates for both cameras.</small>',s)
 s=s.replace('__RECORDS__',json.dumps(rows).replace('<',r'\u003c'))
 s=s.replace('</details>',get(Path('replay.html'))+'</details>',1).replace('function load(){',get(Path('replay.js'))+'\nfunction load(){step=0;drawSequence();')
 s=s.replace('</style>','#replay{max-width:620px;background:#fff;padding:12px;margin-top:12px}#replay table{width:100%;table-layout:fixed;border-collapse:collapse}#replay td,#replay th{font-variant-numeric:tabular-nums;overflow-wrap:anywhere}#replay th:first-child{width:16%}#frames td, #replay th{padding:6px 4px;text-align:left}#replay .changed{background:#ffefb9;color:#462e08}</style>')
 Path(page+'.html').write_text(s,encoding='utf8')

build('Review','control','nudge')

build('Revision','prior','nudge')
