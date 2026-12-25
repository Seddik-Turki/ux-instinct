from pathlib import Path
import sys,base64
lab=Path.cwd()
sys.path.insert(0,str(lab.parent/'research-310'))
from common import *
from responsive import responsive
import math
def check(f,mode):
 d=read(lab/(f.stem+'.'+mode+'.json'))
 assert d['source']==matches(f)['output'] and not d.get('issue') and not d['errors'],f
 assert d['turned'] and d['drag']
 ev=d['events']
 assert all(e[1] for e in ev)
 moves=[e for e in ev if e[0]=='pointermove' and e[4]==1]
 assert len(moves)>=2 and moves[-1][2]-moves[-2][2]==2 and moves[-1][3]==moves[-2][3]
 assert any(e[0]=='resize' for e in ev)==(mode=='resize')
 return d
if __name__=='__main__':
 scores=[]
 rows=[]
 for i in [1,2]:
  for model in models:
   key='show'+str(i)+'-'+model.split('-')[-1]
   apps=[];runs=[]
   for rev,arm in [('307','control'),('310','nudge')]:
    name=key+'-'+arm
    f=out/(name+'.html')
    assert matches(f)['model']==model
    apps.append(render(get(f)))
    shots={}
    for mode in ['same','resize']:
     d=check(f,mode)
     shots[mode]={}
     for k in ['orbit','held','window','tiny','drop','undo']:
      shot=lab/(name+'.'+mode+'.'+k+'.jpg')
      shots[mode][k]=dict(coords=d[k]['coords'],img=base64.b64encode(shot.read_bytes()).decode())
     scores.append({k:d[k] for k in ['name','mode','turned','drag','jump','cancelled','landed','history','persisted']})
    runs.append(shots)
   rows.append(dict(id='resize328-'+key,model=model,label='Canopy · Pair '+str(len(rows)+1),apps=apps,runs=runs,task='Use Resize replay. Compare the movement after a two-pixel step with and without a resize. In the live apps, orbit, drag Iris and release. Can you undo the drop?'))
 with open('comparison.csv','w',newline='') as h:
  w=csv.DictWriter(h,fieldnames=scores[0]);w.writeheader();w.writerows(scores)
 s=get(root.parent/'research-58/review.template.html')
 s=s.replace('58-v1','328-Review-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 328 · Canopy').replace('round58.csv','round328.csv')
 s=re.sub(r'<small>Both revisions.*?</small>','<small>Same apps as round 310. Live previews use simulated storage. Resize replay uses captures from original files.</small>',s)
 s=responsive(s)
 s=s.replace('<button id="both">','<button id="motionOpen">Resize replay</button><button id="both">',1).replace('<div id="panels">',get(lab/'motion.html')+'<div id="panels">',1)
 s=s.replace('function load(){',get(root/'toolbar.js')+'\n'+get(lab/'motion.js')+'\nfunction load(){',1)
 (lab/'Review.html').write_text(s.replace('__RECORDS__',json.dumps(rows).replace('<',r'\u003c')),encoding='utf8')
