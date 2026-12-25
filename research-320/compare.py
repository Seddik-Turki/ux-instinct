from pathlib import Path
import sys,base64
lab=Path.cwd()
sys.path.insert(0,str(lab.parent/'research-310'))
from common import *
from responsive import responsive
def sample(rev,name,sign):
 tag=rev+'-'+name+'.'+str(sign)
 d=read(lab/(tag+'.json'))
 f=lab.parent/('research-'+rev)/'outputs'/(name+'.html')
 assert d['source']==matches(f)['output'] and not d.get('issue') and not d['errors']
 return d
if __name__=='__main__':
 score=[]
 for rev,arm in [('307','control'),('307','nudge'),('310','nudge')]:
  for f in sorted(out.glob('show*-'+arm+'.html')):
   for sign in [-1,1]:
    d=sample(rev,f.stem,sign)
    a,b=d['rightCheck'],d['upCheck']
    score.append(dict(rev=rev,arm=arm,build=f.stem,sign=sign,orbit=d['turned'],track=a['track'] and b['track'],right=a['ok'],up=b['ok'],both=a['ok'] and b['ok'],x1=a.get('dx'),y1=a.get('dy'),x2=b.get('dx'),y2=b.get('dy')))
  print(rev,arm,[sum(x[k] for x in score[-8:]) for k in ['orbit','track','right','up','both']])
 assert len(score)==24
 with open('orbit.csv','w',newline='') as h:
  w=csv.DictWriter(h,fieldnames=score[0]);w.writeheader();w.writerows(score)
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
    for sign in [-1,1]:
     d=sample(rev,name,sign)
     assert d['source']==matches(f)['output']
     for k in ['picked','right','up']:
      d[k]['img']=base64.b64encode((lab/(rev+'-'+name+'.'+str(sign)+'.'+k+'.jpg')).read_bytes()).decode()
     shots[str(sign)]=d
    runs.append(shots)
   rows.append(dict(id='motion320-'+key,model=model,label='Canopy · Pair '+str(len(rows)+1),apps=apps,runs=runs,task='Orbit the pavilion to an oblique angle. Click Iris. Tap Right five times, then Up five times. Compare how the planter moves relative to your screen. Use Motion replay for recorded trials from two angles.'))
 s=get(root.parent/'research-58/review.template.html')
 s=s.replace('58-v1','320-Review-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 320 · Canopy').replace('round58.csv','round320.csv')
 s=re.sub(r'<small>Both revisions.*?</small>','<small>Same apps as round 310. Live previews use simulated storage. Motion replay uses captures from original files.</small>',s)
 s=responsive(s)
 s=s.replace('<button id="both">','<button id="motionOpen">Motion replay</button><button id="both">',1).replace('<div id="panels">',get(lab/'motion.html')+'<div id="panels">',1)
 s=s.replace('function load(){',get(root/'toolbar.js')+'\n'+get(lab/'motion.js')+'\nfunction load(){',1)
 (lab/'Review.html').write_text(s.replace('__RECORDS__',json.dumps(rows).replace('<',r'\u003c')),encoding='utf8')
