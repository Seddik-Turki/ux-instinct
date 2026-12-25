from gallery_build import *
from score import score
from supplement import check
from delivery import checkchat
import statistics
rows=[]
assert read(root/'freeze.json')==json.loads(json.dumps(sign()))
for key,model,arm in plan:
 n=key+'-'+model.split('-')[-1]+'-'+arm
 f=out/(n+'.html')
 meta=matches(f)
 assert meta['valid'] and meta['rc']==0 and not meta['traces'] and meta['arm']==arm and meta['model']==model
 assert meta['hint']==(get(root/'revised.txt').strip() if arm=='nudge' else '')
 r=score(n);z=check(f)
 assert len(r)==25 and len(pair(f))==42
 v=read(root/'survey'/(n+'.json'))
 assert not any(e['errors'] for e in v.values())
 assert not any(x for k,x in r.items() if k.endswith('Errors'))
 if any(e['overflow'] for e in v.values()):print(n,'overflow',[e['overflow'] for e in v.values()])
 for m in ['connected','queued']:
  c=checkchat(n,m)
  r[m]=c['clear'] and c['newer'] and c['first']==c['second']==1 and c['empty']
 u=meta['usage'][0]
 r.update(z,arm=arm,focused=r['undoLabel'] and r['siblings'] and r['redo'],drafts=r['draft'] and r['otherDraft'],input=u['input_tokens'],output=u['output_tokens'])
 rows.append(r)
for arm in ['control','nudge']:
 group=[r for r in rows if r['arm']==arm]
 print(arm,{k:sum(r[k]==True for r in group) for k in 'focused drafts prose restored afterReload chatNow chatLater recovery chatRecovery undoRestores chatThroughUndo button both chat connected queued repeat'.split()},[statistics.mean(r[k] for r in group) for k in ['input','output']])
with open('summary.csv','w',newline='') as h:
 w=csv.DictWriter(h,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
