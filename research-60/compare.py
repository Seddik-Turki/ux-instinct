from pathlib import Path
import sys,json,statistics
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent/'research-59'))
import measure
models=[measure.load(k) for k in [57,59]]
get=lambda p:p.read_text(encoding='utf8')
read=lambda p:json.loads(get(p))
sets={}
report={}
for name in ['held','fresh']:
 d=read(root/'held.json' if name=='held' else root.parent/'research-59/fresh.json')
 rows=[]
 decisions=[read(root/f'{name}-{m}.scores') for m in ['sol','astra']]
 for i,(target,q) in enumerate(d):
  vs=[]
  def add(ids,body,valid=True):
   assert len(body)<=1450
   vs.append(dict(ids=ids,body=body,match=valid and (target.lstrip('!') in ids)==(target[0]!='!')))
  for m in models:add(*m.select(q))
  for scores in decisions:
   a=scores[i]
   assert a['target']==target and a['q']==q
   keys=a['ids'] if a['valid'] else []
   ids,body=models[1].render(keys,any(k in keys for k in ['picking','framing','selectiontree','manipulation'])) if keys else ([], '')
   add(ids,body,a['valid'])
  rows.append(dict(id=i+1,target=target,brief=q,versions=vs))
 sets[name]=rows
 for j,kind in enumerate(['2.14.0','2.14.1','sol','astra']):
  pos=[r['versions'][j] for r in rows if not r['target'].startswith('!')]
  neg=[r['versions'][j] for r in rows if r['target'].startswith('!')]
  stats=dict(hit=sum(v['match'] for v in pos),skip=sum(v['match'] for v in neg),silent=sum(not v['ids'] for v in neg),meanIDs=round(statistics.mean(len(v['ids']) for v in pos+neg),2),chars=round(statistics.mean(len(v['body']) for v in pos)))
  print(name,kind,stats)
  report[name+'-'+kind]=stats
(root/'totals.json').write_text(json.dumps(report,indent=2))
(root/'scores.json').write_text(json.dumps(sets,indent=2))
s=get(root.parent/'research-57/lab.html')
s=s.replace('Instinct &nbsp; / &nbsp; 57','Instinct &nbsp; / &nbsp; 60').replace('research-51','research-58')
s=s[:s.index('<nav>')]+"""<nav><select id=group aria-label="Test set"><option value=held>Held out · Sol wording</option><option value=fresh>Diagnostic · Astra wording</option></select>
<select id=base aria-label="Local rules"><option value=1>Rules · 2.14.1</option><option value=0>Rules · 2.14.0</option></select>
<select id=model aria-label="Guided classifier"><option value=2>Topic guide · Sol</option><option value=3>Topic guide · Astra</option></select>
"""+s[s.index('<select id=filter'):]
s=s.replace('Preview misses','Guide misses').replace('The result says nothing about the appearance or behavior of the finished app.','The model was explicitly asked to classify batches of requests using a short guide. The page shows the cards the renderer could supply. App generation and automatic invocation were not tested here.')
s=s.replace("['external','unseen'].includes(g)","true,m=+$('model').value").replace('versions[2]','versions[m]').replace('[b,2]','[b,m]').replace("['2.13.8','First revision','Preview']","['2.14.0','2.14.1','Sol','Astra']").replace("['2.13.8','First revision','2.14.0 preview']","['2.14.0','2.14.1','Sol','Astra']")
s=s.replace('Orange underlines mark missed expectations.','Orange underlines mark guide misses. A matching exclusion can still contain other topics.')
(root/'Compare.html').write_text(s.replace('DATA_HERE',json.dumps(sets).replace('<',r'\u003c')),encoding='utf8')
