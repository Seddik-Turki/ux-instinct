from pathlib import Path
import math,json,csv,statistics
rows=[]
for n in [218,227]:
 for f in sorted(Path(str(n)).glob('*.narrow')):
  if not f.with_suffix('.fixed').exists():continue
  a,b=[json.loads(t.read_text()) for t in [f.with_suffix('.fixed'),f]]
  for r in [a,b]:
   assert not r.get('errors') and not r.get('issue'),(f,r.get('issue'))
  def gap(r,key='release',start='preview'):return round(math.dist(r[key][1],r[start][1]),4)
  u=gap(a)
  d=gap(b)
  match=all(r['trusted'] and r['picked'] for r in [a,b]) and a['start']==b['start'] and a['preview']==b['preview']
  cancel=b['start']==b['release']
  rows.append(dict(study=n,name=f.stem,arm=f.stem.split('-')[-1],matched=int(match),fixed=u,narrow=d,resize=gap(b,'resized'),last=gap(b,'tiny','resized'),jump=int(match and not cancel and d>max(.75,3*u)),cancel=int(cancel),history=int(b['history'])))
print(len(rows))
for arm in ['control','nudge']:
 group=[r for r in rows if r['arm']==arm]
 if group:print(arm,[sum(x[k] for x in group) for k in ['matched','jump','cancel','history']],[statistics.median(x[k] for x in group) for k in ['fixed','narrow']])
for r in rows:
 if not r['matched']:print(r)
if len(rows)==16:
 with open('results.csv','w',newline='') as h:
  w=csv.DictWriter(h,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
