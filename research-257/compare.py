from pathlib import Path
import sys,json,hashlib,re
lab=Path.cwd()
from common import *
rows=[]
tap=['selected','moved','undo','redo']
drag=['start','preview','resized','tiny','release','undo','redo']
fields={'canvas':tap,'list':tap,'shift':drag,'steady':drag,'move':drag,'narrow':drag,'fixed':drag}
pictures=['selected','moved','preview','resized','tiny']
for n,title,word in [(257,'Footlights','staircase')]:
 for i in (1,2):
  for model in ['gpt-6.3-astra','gpt-6.2-sol']:
   apps=[];probes=[]
   name=f'show{i}-'+model.split('-')[-1]
   for arm in ('control','nudge'):
    f=lab.parent/f'research-{n}/outputs/{name}-{arm}.html'
    meta=matches(f)
    assert meta['hint']==('' if arm=='control' else get(root/'revised.txt').strip())
    assert meta['model']==model and meta['arm']==arm and sha(f.read_bytes())==meta['output']
    apps.append(render(get(f)))
    trace={}
    def asset(mode,suffix=''):
     directory=lab/'shifts' if mode in ['shift','steady','move'] else out
     return directory/(f.stem+'.'+('narrow' if mode=='move' else mode)+suffix)
    if f.stem=='show1-astra-control':
     assert meta['output']=='206ed8607422be019f04f3dc3090906760126ec3b8abc2035abf394a5b4cb3c3'
     import base64
     probes.append(dict(failed=True,images={'initial':base64.b64encode(f.with_suffix('.1280.jpg').read_bytes()).decode()}))
     continue
    for key,steps in fields.items():
     r=read(asset(key))
     assert r['source']==meta['output'] and not r['errors'] and not r.get('issue')
     trace[key]=[r[k] for k in steps]
    import base64
    trace['images']={mode+k:base64.b64encode(asset(mode,k+'.jpg').read_bytes()).decode() for mode in fields for k in fields[mode] if k in pictures}
    probes.append(trace)
   task='Click the blue staircase on the stage. Try Right, Undo and Redo. Repeat from the scenery inventory. In the replay, compare the same drag after a page shift or a resize. Can you tell where the staircase will land?'
   rows.append(dict(id=f'turn{n}-{name}',label=f'{title} · Set design · {len(rows)+1}',model=model,apps=apps,trace=probes,word=word,task=task))
s=get(lab.parent/'research-58/review.template.html')
s=s.replace('58-v1','257-Review-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 257 · Footlights').replace('round58.csv','round257.csv')
s=re.sub(r'<small>Both revisions.*?</small>','<small>Rate the design first. Choose A or B at the top to give one stage the whole width. The replay uses the original files.</small>',s)
s=s.replace('</details>',get(lab/'replay.html')+'</details>',1).replace('function load(){',get(lab/'replay.js')+'\nfunction load(){drawSteps();')
from responsive import responsive
s=responsive(s)
Path('Review.html').write_text(s.replace('__RECORDS__',json.dumps(rows).replace('<',r'\u003c')),encoding='utf8')
