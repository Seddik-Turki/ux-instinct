from pathlib import Path
import sys,json,hashlib,re
lab=Path.cwd()
from common import *
rows=[]
tap=['selected','moved','undo','redo']
drag=['start','preview','resized','tiny','release','undo','redo']
fields={'canvas':tap,'list':tap,'tab':tap,'camera':['selected','moved','presetPose','after','undo','redo'],'shift':drag,'steady':drag,'move':drag,'narrow':drag,'fixed':drag}
pictures=['presetPose','after','selected','moved','preview','resized','tiny']
for n,title,word in [(264,'Loft','armchair')]:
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
    for key,steps in fields.items():
     r=read(asset(key))
     assert r['source']==meta['output'] and not r['errors'] and not r.get('issue')
     trace[key]=[r[k] for k in steps]
    import base64
    trace['images']={mode+k:base64.b64encode(asset(mode,k+'.jpg').read_bytes()).decode() for mode in fields for k in fields[mode] if k in pictures}
    trace['reached']=read(f.with_suffix('.tab'))['reached']
    probes.append(trace)
   task='Click the blue armchair in the room. Try Right, Undo and Redo. Repeat from the furniture inventory. Try Tab to reach the armchair without clicking. In the replay, compare the same drag after a page shift or a resize. Can you tell where the armchair will land?'
   rows.append(dict(id=f'turn{n}-{name}',label=f'{title} · Furniture · {len(rows)+1}',model=model,apps=apps,trace=probes,word=word,task=task))
s=get(lab.parent/'research-58/review.template.html')
s=s.replace('58-v1','264-Review-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 264 · Loft').replace('round58.csv','round264.csv')
s=re.sub(r'<small>Both revisions.*?</small>','<small>Rate the design first. Choose A or B at the top to give one room the whole width. The replay uses the original files.</small>',s)
s=s.replace('</details>',get(lab/'replay.html')+'</details>',1).replace('function load(){',get(lab/'replay.js')+'\nfunction load(){drawSteps();')
from responsive import responsive
s=responsive(s)
Path('Review.html').write_text(s.replace('__RECORDS__',json.dumps(rows).replace('<',r'\u003c')),encoding='utf8')
