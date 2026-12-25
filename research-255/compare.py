from pathlib import Path
import sys,json,hashlib,re
lab=Path.cwd()
sys.path.insert(0,str(lab.parent/'research-253'))
from common import *
rows=[]
tap=['selected','moved','undo','redo']
drag=['start','preview','resized','tiny','release','undo','redo']
fields={k:drag for k in ['shift','steady','narrow','fixed','cancel','reverse']}
pictures=['selected','moved','preview','resized','tiny']
for n,title,word in [(255,'Switchyard','pyramid')]:
 for i in (1,):
  for model in ['gpt-6.2-sol']:
   apps=[];probes=[]
   name='offset'
   for arm in ('original','adjusted'):
    f=lab/(arm+'.html')
    meta=read(f.with_suffix('.json'))
    assert sha(f.read_bytes())==meta['output']
    apps.append(render(get(f).replace('</body>',get(lab/'trigger.html')+'</body>')))
    trace={}
    for key,steps in fields.items():
     r=read(lab/(f.stem+'.'+key))
     assert r['source']==meta['output'] and not r['errors'] and not r.get('issue')
     trace[key]=[r[k] for k in steps]
    import base64
    trace['images']={mode+k:base64.b64encode((lab/(f.stem+'.'+mode+k+'.jpg')).read_bytes()).decode() for mode in fields for k in fields[mode] if k in pictures}
    probes.append(trace)
   task='In each live preview, click Shift on next drag. Drag the blue pyramid at least 24 pixels. When the park moves down, release. Compare where the pyramid lands. Use Reset shift to repeat.'
   rows.append(dict(id=f'shift{n}-{name}',label=f'{title} · Page shift · {len(rows)+1}',model=model,apps=apps,trace=probes,word=word,task=task))
s=get(lab.parent/'research-58/review.template.html')
s=s.replace('58-v1','255-Review-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 255 · Page shift').replace('round58.csv','round255.csv')
s=re.sub(r'<small>Both revisions.*?</small>','<small>Same design on both sides. Choose Tie for design if both look identical. The extra shift button is for testing.</small>',s)
s=s.replace('</details>',get(lab/'replay.html')+'</details>',1).replace('function load(){',get(lab/'replay.js')+'\nfunction load(){drawSteps();')
from responsive import responsive
s=responsive(s).replace('Skill on ','Adjustment on ')
Path('Review.html').write_text(s.replace('__RECORDS__',json.dumps(rows).replace('<',r'\u003c')),encoding='utf8')
