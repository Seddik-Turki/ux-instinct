from pathlib import Path
import sys,json,hashlib,re
lab=Path.cwd()
sys.path.insert(0,str(lab.parent/'research-227'))
from common import *
rows=[]
fields={'resize': ['start', 'moved', 'narrow', 'undo', 'side', 'redo', 'large', 'back', 'last']}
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
    import base64
    trace['images']={k:base64.b64encode((lab/str(n)/(f.stem+'.'+k+'.jpg')).read_bytes()).decode() for k in ['narrow','side','undo']}
    probes.append(trace)
   task=f'In Solo, select the blue {word} in the inventory and tap Right. Narrow your window, undo, resize and redo. Open the recorded trial to compare the original screen captures.'
   rows.append(dict(id=f'reflow{n}-{name}',label=f'{title} · Resize and undo · {len(rows)+1}',model=model,apps=apps,trace=probes,word=word,task=task))
s=get(lab.parent/'research-58/review.template.html')
s=s.replace('58-v1','240-Review-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 240 · Resize and undo').replace('round58.csv','round240.csv')
s=re.sub(r'<small>Both revisions.*?</small>','<small>Follow-up on existing generated apps. Use Solo and click inside the app to test its keys. Votes here are separate from the earlier design comparisons.</small>',s)
s=s.replace('</details>',get(lab/'replay.html')+'</details>',1).replace('function load(){',get(lab/'replay.js')+'\nfunction load(){drawSteps();')
Path('Review.html').write_text(s.replace('__RECORDS__',json.dumps(rows).replace('<',r'\u003c')),encoding='utf8')
