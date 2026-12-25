import csv,json
from pathlib import Path
for i in [406,407]:
 d=Path('../research-'+str(i))
 rows=list(csv.DictReader((d/'results.csv').open()))
 print(i)
 for a in ['control','nudge']:
  sub=[r for r in rows if r['app'].endswith(a)]
  assert len(set(r['app'] for r in sub))==4
  if i==406:
   for k in ['flag','cancel','prose','draft']:
    print(a,k,[r['app']+' '+r['mode'] for r in sub if r[k]=='True' and k=='flag' or r[k]=='False' and k!='flag' and (k!='cancel' or a!='control')])
   print('cancels',sum(r['cancel']=='True' for r in sub))
   for r in sub:
    if r['flag']=='True':
     j=json.loads((d/'captures'/(r['app']+'.'+r['mode']+'.json')).read_text())
     print([j[k]['angles'] for k in ['drag','settle','still','tiny']])
  else:
   print(a,[(r['mode'],r['notes'],r['early'],r['once'],r['committed'],r['recovery'],r['unexpected']) for r in sub])
 if (d/'tabChecks.json').exists():
  for k,n in [('revision-checks',16),('allFull',8),('tabChecks',8)]:
   assert len(json.loads((d/(k+'.json')).read_text()))==n
  assert not (d/'events.jsonl').exists()
  print('QA data present')
