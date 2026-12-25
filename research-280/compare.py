from results import *
from responsive import responsive
import base64
lab=Path.cwd()
ver=lab.name.split('-')[-1]
rows=[]
from preview import preview
for i in [1,2]:
 for m in models:
  key='show'+str(i)+'-'+m.split('-')[-1]
  apps=[];samples=[];runs=[]
  for arm in ['control','nudge']:
   name=key+'-'+arm
   f=out/(name+'.html')
   meta=matches(f)
   assert meta['hint']==('' if arm=='control' else get(root/'revised.txt').strip())
   assert meta['model']==m and meta['arm']==arm
   apps.append(preview(f))
   samples.append({str(w):base64.b64encode(f.with_suffix('.'+str(w)+'.jpg').read_bytes()).decode() for w in [320,390,600,768,1280]})
   runs.append({k:present(name,k) for k in scenes})
  rows.append(dict(id='turn'+ver+'-'+key,label='Tideline · Pair '+str(len(rows)+1),model=m,apps=apps,samples=samples,runs=runs,task='Edit a visitor briefing. Go offline, send Signal 419 and start Pine 826. Change departure and return. Reopen and reconnect. Check the notes, transcript and next draft.'))
s=get(root.parent/'research-58/review.template.html')
s=s.replace('58-v1',ver+'-Review-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round '+ver+' · Tideline').replace('round58.csv','round'+ver+'.csv')
s=re.sub(r'<small>Both revisions.*?</small>','<small>Rate design first. Compare sizes shows original captures. Live previews simulate storage. Recorded trials used the original files in separate browser contexts.</small>',s)
s=s.replace('</details>',get(root/'replay.html')+'</details>',1).replace('function load(){',get(root/'replay.js')+'\nfunction load(){step=0;drawSequence();',1)
s=responsive(s)
s=s.replace('<button id="both">','<button id="compareSize">Compare sizes</button><button id="both">',1).replace('<div id="panels">',get(root/'visual.html')+'<div id="panels">',1)
s=s.replace('function load(){',get(root/'visual.js')+'\nfunction load(){',1)
Path('Review.html').write_text(s.replace('__RECORDS__',json.dumps(rows).replace('<',r'\u003c')),encoding='utf8')
