from branch import base,modes,steps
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
   task='Click the vase on the canvas and try Right and Left. Next select the red urn and hold Right. While the key is down, drag the blue vase. Release the key and then the mouse. Undo twice. Try again, pressing Escape before releasing the mouse.'
   rows.append(dict(id=name+'-'+base+'-'+new,model=model,label='Kiln · Held key during drag · '+str(len(rows)+1),apps=apps,task=task,images=[images(out/(name+'-'+a+'.html')) for a in [base,new]],samples=[samples(out/(name+"-"+a+".html")) for a in [base,new]]))
 s=get(root.parent/'research-58/review.template.html')
 s=s.replace('58-v1','227-'+page+'-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 227 · Kiln · Held key during drag · '+page).replace('round58.csv','round227-'+page+'.csv').replace('Skill on ',('Frozen on ' if new=='guided' else '2.17.50 on ')).replace('trial,model,skill','trial,model,comparison')
 s=re.sub(r'<small>Both revisions.*?</small>','<small>Judge the layout first. Use Solo for space. Undo with Ctrl+Z and redo with Ctrl+Shift+Z. The first five recordings compare inventory and canvas focus. The next ten recordings vary the order of key release, selection, drag and cancellation. The table shows coordinates measured in the original apps.</small>',s)

 s=s.replace('</details>',get(Path('replay.html'))+'</details>',1).replace('function load(){',get(Path('replay.js'))+'\nfunction load(){step=0;drawSequence();')
 s=s.replace('</style>','#replay{max-width:960px;background:#fff;padding:12px;margin-top:12px}#replay table{width:100%;table-layout:fixed;border-collapse:collapse}#replay td,#replay th{font-variant-numeric:tabular-nums;overflow-wrap:anywhere}#replay th:first-child{width:16%}#frames td, #replay th{padding:6px 4px;text-align:left}#replay .changed{background:#ffefb9;color:#462e08}</style>')
 s=s.replace('__RECORDS__',json.dumps(rows).replace('<',r'\u003c'))
 Path(page+'.html').write_text(s,encoding='utf8')

build('Review','control','nudge')


