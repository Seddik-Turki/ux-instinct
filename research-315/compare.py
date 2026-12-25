import sys,base64
from pathlib import Path
lab=Path.cwd()
sys.path.insert(0,str(lab.parent/'research-310'))
from common import *
from responsive import responsive
steps=['start','first','second','back','preview','cancelled','released','redo','undo','restored']
def result(rev,name,action):
 src=lab.parent/('research-'+rev)/'outputs'/(name+'.html')
 d=read(lab/(rev+'-'+name+'.'+action+'.json'))
 assert d['source']==matches(src)['output'] and not d['errors'] and not d.get('issue') and d['event']
 return d
def build():
 scores=[]
 for rev,arm in [('307','control'),('307','nudge'),('310','nudge')]:
  for action in ['escape','blur']:
   group=[]
   for f in sorted(out.glob('show*-'+arm+'.html')):
    d=result(rev,f.stem,action)
    group.append(d)
    scores.append({k:d[k] for k in ['name','rev','action','keys','history','drag','rollback','keptRedo','ok']})
   print(rev,arm,action,[sum(d[k] for d in group) for k in ['keys','history','drag','rollback','keptRedo','ok']])
 assert len(scores)==24
 with open('scores.csv','w',newline='') as file:
  w=csv.DictWriter(file,fieldnames=scores[0]);w.writeheader();w.writerows(scores)
 rows=[]
 for i in [1,2]:
  for m in models:
   key='show'+str(i)+'-'+m.split('-')[-1]
   trace=[];apps=[]
   for rev,arm in [('307','control'),('310','nudge')]:
    name=key+'-'+arm
    f=out/(name+'.html')
    assert matches(f)['model']==m
    apps.append(render(get(f)))
    trace.append({act:[d[x] for x in steps] for act in ['escape','blur'] for d in [result(rev,name,act)]})
   rows.append(dict(id='cancel315-'+key,model=m,label='Canopy · Pair '+str(len(rows)+1),apps=apps,trace=trace,task='Select Iris. Tap Right twice. Undo once. Drag the planter and press Escape before release. Move the mouse a little farther and release. Redo. Did the second tap come back? Try outside full screen if Escape exits it.'))
 s=get(root.parent/'research-58/review.template.html')
 s=s.replace('58-v1','315-Review-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 315 · Cancel a drag').replace('round58.csv','round315.csv')
 s=re.sub(r'<small>Both revisions.*?</small>','<small>These are the same apps as round 310. Compare the recorded steps after rating the design. The live apps use simulated storage.</small>',s)
 s=responsive(s)
 replay=re.sub(r'<option value="interrupt".*?</select>','<option value="escape">Escape during drag</option><option value="blur">Switch focus during drag</option></select>',get(root/'replay.html')).replace('Tap a capture to enlarge it. ','')
 js=get(root/'replay.js')
 js="""const presets=[],cues={};
 cues.escape=['Initial placement. Click Iris.','Tap Right.','Tap Right again.','Undo once.','Drag Iris. Keep holding.','Press Escape.','Move farther, then release.','Redo the second arrow step.','Undo it again.','Reload. Did the first arrow step survive?'];
 cues.blur=cues.escape.map((v,i)=>i===5?'Focus another frame.':v);
 """+js[js.index('let step='):]
 s=s.replace('</details>',replay+'</details>',1).replace('function load(){',get(root/'toolbar.js')+'\n'+js+'\nfunction load(){drawSteps();',1)
 Path('Review.html').write_text(s.replace('__RECORDS__',json.dumps(rows).replace('<',r'\u003c')),encoding='utf8')
if __name__=='__main__':build()
