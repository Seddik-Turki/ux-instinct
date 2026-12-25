from gallery_build import *
from score import score
from supplement import check
from delivery import checkchat
import statistics
assert read(root/'freeze.json')==json.loads(json.dumps(sign()))
rows=[]
for key,model,_ in plan:
 for arm in ['control','previous','revised']:
  base=previous if arm=='previous' else root
  n=key+'-'+model.split('-')[-1]+'-'+('control' if arm=='control' else 'nudge')
  f=base/'outputs'/(n+'.html')
  meta=matches(f)
  assert meta['valid'] and meta['rc']==0 and not meta['traces'] and meta['model']==model
  assert meta['hint']==('' if arm=='control' else get(base/'revised.txt').strip())
  smoke=read(smokePath(f));pics=pair(f)
  assert len(pics)==57
  u=meta['usage'][0]
  r=dict(app=n,arm=arm,input=u['input_tokens'],output=u['output_tokens'],replays=sum(bool(img) for img,c in pics.values()),errors=len(smoke['errors']),message=smoke['reload']['copies']==1)
  if smoke['errors']:
   raise RuntimeError((n,smoke['errors']))
   r['status']='editor failure'
  elif arm=='previous':
   r['status']='tested'
   prior=next(a for a in csv.DictReader((previous/'summary.csv').open()) if a['app']==n)
   for k in ['focused','drafts','prose','restored','recovery','chatLater','connected','queued','button','both']:r[k]=prior[k]=='True'
  else:
   v=score(n);z=check(f)
   assert len(v)==25 and not any(x for k,x in v.items() if k.endswith('Errors'))
   r.update(status='tested',focused=v['undoLabel'] and v['siblings'] and v['redo'],drafts=v['draft'] and v['otherDraft'],button=z['button'],both=bool(z['both']))
   for k in ['prose','restored','recovery','chatLater']:r[k]=v[k]
   for m in ['connected','queued']:
    c=checkchat(n,m)
    r[m]=c['clear'] and c['newer'] and c['first']==c['second']==1 and c['empty']
  if r['status']=='tested':
   for name in ['both_fields','queue']:
    a=next(t for t in csv.DictReader(open(name+'.csv')) if t['condition']==arm and t['app']==n)
    if name=='both_fields':r['atomic']=all(a[k]=='True' for k in ['labelUndo','labelRedo','essayUndo','essayRedo','labelChat','essayChat'])
    else:r['restart']=all(a[k]=='True' for k in ['clear','typing','reopen','connected','empty']) and a['first']==a['second']=='1'
  rows.append(r)
with open('outcomes.csv','w',newline='') as h:
 w=csv.DictWriter(h,fieldnames=list(dict.fromkeys(k for r in rows for k in r)));w.writeheader();w.writerows(rows)
for a in ['control','previous','revised']:
 g=[r for r in rows if r['arm']==a]
 print(a,sum(r['replays'] for r in g),{k:sum(bool(r.get(k)) for r in g) for k in 'message focused drafts prose restored recovery chatLater connected queued restart atomic button both'.split()},[statistics.mean(r[k] for r in g) for k in ['input','output']])
