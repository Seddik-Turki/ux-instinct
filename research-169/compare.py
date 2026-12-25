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
    hint='' if arm=='control' else get((root if arm=='nudge' else root.parent/'research-114')/'revised.txt').strip()
    assert meta['hint']==hint
    code=render(get(f))

    apps.append(code)
   task='Choose the kiln. Hold Right briefly and release. Tap Right once. Undo twice. Redo twice. Repeat after moving focus away while Right is held, releasing elsewhere and selecting the kiln again.'
   rows.append(dict(id=name+'-'+base+'-'+new,model=model,label='Bayline · '+str(len(rows)+1),apps=apps,task=task,samples=[samples(out/(name+"-"+a+".html")) for a in [base,new]]))
 s=get(root.parent/'research-58/review.template.html')
 s=s.replace('58-v1','169-'+page+'-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 169 · Bayline · '+page).replace('round58.csv','round169-'+page+'.csv').replace('Skill on ',('Frozen on ' if new=='guided' else '2.17.18 on ')).replace('trial,model,skill','trial,model,comparison')
 s=re.sub(r'<small>Both revisions.*?</small>','<small>Judge the layout first. Use Solo for space. Undo with Ctrl+Z and redo with Ctrl+Shift+Z. To compare a precise five-keydown hold, use the recorded steps.</small>',s)
 s=s.replace('__RECORDS__',json.dumps(rows).replace('<',r'\u003c'))
 s=s.replace('</details>',get(Path('replay.html'))+'</details>',1).replace('function load(){',get(Path('replay.js'))+'\nfunction load(){step=0;drawSequence();')
 s=s.replace('</style>','#replay{max-width:620px;background:#fff;padding:12px;margin-top:12px}#frames td, #replay th{padding:4px 14px;text-align:left}#replay .changed{background:#ffefb9;color:#462e08}</style>')
 Path(page+'.html').write_text(s,encoding='utf8')

build('Review','control','nudge')
build('Revision','prior','nudge')


