from pathlib import Path
import sys,base64
lab=Path.cwd()
src=lab
sys.path.insert(0,str(src))
from common import *
from responsive import responsive
from traces import *
assert read(root/'freeze.json')==json.loads(json.dumps(sign()))
rows=[]
for i in (1,2):
 for model in models:
  key='show'+str(i)+'-'+model.split('-')[-1]
  apps=[];trace=[];samples=[];metrics=[]
  for arm in ('control','nudge'):
   name=key+'-'+arm
   f=out/(name+'.html')
   meta=matches(f)
   assert meta['model']==model and meta['arm']==arm
   assert meta['hint']==('' if arm=='control' else get(root/'revised.txt').strip())
   trace.append(probe(f))
   apps.append(render(get(f)))
   pics={};stats={}
   for w in [568,667,720,844,915,1024,390]:
    path=lab/'connected'/(name+'.'+str(w))
    d=read(Path(str(path)+'.json'))
    assert d['source']==meta['output'] and not d.get('issue') and not d['errors']
    stats[str(w)]={**d["mask"],"moved":d.get("moved"),"height":d["height"]}
    pics[str(w)]=base64.b64encode(Path(str(path)+'.jpg').read_bytes()).decode()
   samples.append(pics);metrics.append(stats)
  rows.append(dict(id='short310-'+key,label='Canopy · Pair '+str(len(rows)+1),model=model,apps=apps,trace=trace,samples=samples,metrics=metrics,task='Open Target check. Compare each screenshot first. Choose Show target to check where a direct click lands. Use Left and Right to compare. In the live apps click the planter, then move it with the arrow keys.'))
s=get(lab.parent/'research-58/review.template.html')
s=s.replace('58-v1','310-Review-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 310 · Canopy follow-up').replace('round58.csv','round310.csv')
s=re.sub(r'<small>Both revisions.*?</small>','<small>Follow-up using the four baseline apps from round 307. Rate design before checking interaction. Captures show the original pages scrolled to the scene. The live apps simulate storage.</small>',s)
s=responsive(s)
s=s.replace('<button id="both">','<button id="compareSize">Target check</button><button id="both">',1).replace('<div id="panels">',get(lab/'visual.html')+'<div id="panels">',1)
s=s.replace('function load(){',get(src/'toolbar.js')+'\n'+get(lab/'visual.js')+'\nfunction load(){',1)
s=s.replace('</details>',get(lab/'replay.html')+'</details>',1).replace('function load(){',get(lab/'replay.js')+'\nfunction load(){drawSteps();',1)
Path('Review.html').write_text(s.replace('__RECORDS__',json.dumps(rows).replace('<',r'\u003c')),encoding='utf8')
