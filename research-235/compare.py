from pathlib import Path
import sys,json,hashlib,re
lab=Path.cwd()
sys.path.insert(0,str(lab.parent/'research-227'))
from common import *
rows=[]
fields={'cross':['start','held','inTitle','back','repeat','released','fresh','undo','undo2','redo1','redo','reopened'],'fromTitle':['start','inTitle','back','repeat','released','fresh','undo','redo','reopened'],'text':['start','held','textUndo','emptyUndo','textRedo','undo','redo']}
for n,title,word in [(218,'Orbit Hall','capsule'),(227,'Kiln','vase')]:
 for i in (1,2):
  for model in ['gpt-6.3-astra','gpt-6.2-sol']:
   apps=[];probes=[]
   name=f'show{i}-'+model.split('-')[-1]
   for arm in ('control','nudge'):
    f=lab.parent/f'research-{n}/outputs/{name}-{arm}.html'
    meta=read(f.with_suffix('.json'))
    assert meta['model']==model and meta['arm']==arm and sha(f.read_bytes())==meta['output']
    apps.append(render(get(f)))
    trace={}
    for key,steps in fields.items():
     r=read(lab/str(n)/(f.stem+'.'+key))
     assert r['source']==meta['output'] and not r['errors'] and not r.get('issue')
     trace[key]=[r[k] for k in steps]
    probes.append(trace)
   task=f'In Solo, hold Right in the name field. While holding, click the blue {word} in the inventory. Wait for repeats, release, then tap Right once. Try Undo and Redo.'
   rows.append(dict(id=f'focus{n}-{name}',label=f'{title} · Keyboard focus · {len(rows)+1}',model=model,apps=apps,trace=probes,word=word,task=task))
s=get(lab.parent/'research-58/review.template.html')
s=s.replace('58-v1','235-Review-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 235 · Keyboard focus').replace('round58.csv','round235.csv')
s=re.sub(r'<small>Both revisions.*?</small>','<small>Follow-up on existing generated apps. Use Solo and click inside the app to test its keys. Votes here are separate from the earlier design comparisons.</small>',s)
s=s.replace('</details>',get(lab/'replay.html')+'</details>',1).replace('function load(){',get(lab/'replay.js')+'\nfunction load(){drawSteps();')
Path('Review.html').write_text(s.replace('__RECORDS__',json.dumps(rows).replace('<',r'\u003c')),encoding='utf8')
