from lost import base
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
   task='These are the earlier workshop designs. For the new test, hold Right on the blue cabinet, then tap Right once. Undo twice. Use Recorded test for a release outside the app. Try Right from each side. Then hold Right briefly. Switch to the back view, select the red workbench and tap Right. Undo twice and redo twice. Compare with the same steps in one view. Try dragging the cabinet and pressing Escape before release.'
   rows.append(dict(id=name+'-'+base+'-'+new,model=model,label='Joinery · Interrupted movement · '+str(len(rows)+1),apps=apps,task=task,images=[images(out/(name+'-'+a+'.html')) for a in [base,new]],samples=[samples(out/(name+"-"+a+".html")) for a in [base,new]]))
 s=get(root.parent/'research-58/review.template.html')
 s=s.replace('58-v1','198-'+page+'-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 198 · Joinery · Interrupted movement · '+page).replace('round58.csv','round198-'+page+'.csv').replace('Skill on ',('Frozen on ' if new=='guided' else '2.17.39 on ')).replace('trial,model,skill','trial,model,comparison')
 s=re.sub(r'<small>Both revisions.*?</small>','<small>Judge the layout first. Use Solo for space. Undo with Ctrl+Z and redo with Ctrl+Shift+Z. The first three recordings check whether a held key and a tap undo as two moves. The same designs appeared in round 191. The table shows coordinates measured in the original apps.</small>',s)

 s=s.replace('</details>',get(Path('replay.html'))+'</details>',1).replace('function load(){',get(Path('replay.js'))+'\nfunction load(){step=0;drawSequence();')
 s=s.replace('</style>','#replay{max-width:960px;background:#fff;padding:12px;margin-top:12px}#replay table{width:100%;table-layout:fixed;border-collapse:collapse}#replay td,#replay th{font-variant-numeric:tabular-nums;overflow-wrap:anywhere}#replay th:first-child{width:16%}#frames td, #replay th{padding:6px 4px;text-align:left}#replay .changed{background:#ffefb9;color:#462e08}</style>')
 s=s.replace('__RECORDS__',json.dumps(rows).replace('<',r'\u003c'))
 Path(page+'.html').write_text(s,encoding='utf8')

build('Review','control','nudge')


