from pathlib import Path
import csv,json
rows=[]
for f in sorted(Path('.').glob('*.keys')):
 a,b=[json.loads(f.with_suffix('.'+ext).read_text()) for ext in ['keys','browser']]
 assert a['source']==b['source'] and not any(d.get('issue') or d['errors'] for d in (a,b))
 group=a['name'].split('-')[-1]
 r=dict(study=a['study'],name=a['name'],group=group)
 for d in [a,b]:
  for k in ['pass','revived','once','leaked','focus']:r[d['kind']+'_'+k]=int(d[k])
  r[d['kind']+'_double']=int(any('Signal 419Signal 419' in v[0] for v in d['steps']))
 rows.append(r)
assert len(rows)==32
with open('results.csv','w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]))
 w.writeheader()
 w.writerows(rows)
for group in ['control','prior','nudge']:
 g=[r for r in rows if r['group']==group]
 print(group,len(g),{k:sum(r[k] for r in g) for k in list(rows[0])[3:]})
