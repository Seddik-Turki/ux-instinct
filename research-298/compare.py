from pathlib import Path
import sys,base64
lab=Path.cwd()
src=lab.parent/'research-284'
sys.path.insert(0,str(src))
from common import *
from responsive import responsive
rows=[]
for i in (1,2):
 for model in models:
  key='show'+str(i)+'-'+model.split('-')[-1]
  apps=[];samples=[]
  for arm in ('control','nudge'):
   name=key+'-'+arm
   f=out/(name+'.html')
   meta=matches(f)
   assert meta['model']==model and meta['arm']==arm
   apps.append(render(get(f)))
   pics={}
   for w in [568,844,1024,390]:
    path=lab/(name+'.'+str(w))
    d=read(Path(str(path)+'.json'))
    assert d['source']==meta['output'] and not d.get('issue') and not d['errors']
    pics[str(w)]=base64.b64encode(Path(str(path)+'.jpg').read_bytes()).decode()
   samples.append(pics)
  rows.append(dict(id='short298-'+key,label='Daybreak · Pair '+str(len(rows)+1),model=model,apps=apps,samples=samples,task='Open Short windows. Can you see and reach the blue pedestal without the camera controls getting in your way? Use Left and Right to compare. In the live apps click the pedestal, then move it with the arrow keys.'))
s=get(lab.parent/'research-58/review.template.html')
s=s.replace('58-v1','298-Review-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 298 · Daybreak').replace('round58.csv','round298.csv')
s=re.sub(r'<small>Both revisions.*?</small>','<small>These are the same apps as round 284 with a new side assignment. Captures show the original pages scrolled to the scene. The live apps simulate storage.</small>',s)
s=responsive(s)
s=s.replace('<button id="both">','<button id="compareSize">Short windows</button><button id="both">',1).replace('<div id="panels">',get(lab/'visual.html')+'<div id="panels">',1)
s=s.replace('function load(){',get(src/'toolbar.js')+'\n'+get(src/'visual.js')+'\nfunction load(){',1)
Path('Review.html').write_text(s.replace('__RECORDS__',json.dumps(rows).replace('<',r'\u003c')),encoding='utf8')
