import evidence as e
from evidence import *
rows={}
for n in cfg:
 for m in scenarios:
  rows[n,m]=inspect_case(out/(n+'.html'),m)[1]
for arm in ['control','prior','nudge']:
 for m in scenarios:
  rr=[v for (_,mode),v in rows.items() if v['arm']==arm and mode==m]
  assert len(rr)==4
  print(arm,m,{k:sum(x[k] or 0 for x in rr) for k in ['drag','restored','note','typed','plan','draft','errors']})
for n in cfg:
 if any(rows[n,'pause'][k]!=rows[n,'edit'][k] for k in ['note','plan','draft','restored']):
  for m in scenarios:
   second=inspect_case(out/(n+'.html'),m,2)[1]
   assert second==dict(rows[n,m],run=2)
  print(n,'reproduced')
e.folder=lab/'closing'
data=[]
for n in ['show2-astra-control','show2-sol-control','show2-astra-nudge','show2-sol-nudge']:
 for i in [1,2]:
  row=inspect_case(out/(n+'.html'),'edit',i)[1]
  r=read(e.folder/f'{n}.edit.{i}.json')
  data.append(dict(app=n,last='rigging' if i==1 else 'plan',**{k:r[k] for k in ('pre','mid','post')},fields=[row[k] for k in ['plan','note','draft']]))
  print(n,i,data[-1]['fields'],r['post'])
(lab/'close-order.json').write_text(json.dumps(data,indent=2))
