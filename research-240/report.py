from pathlib import Path
import csv,json
rows=[]
for n in [218,227]:
 for f in sorted(Path(str(n)).glob('*.resize')):
  d=json.loads(f.read_text())
  assert not d.get('errors') and not d.get('issue'),(f,d.get('issue'))
  r=dict(study=n,name=f.stem,arm=f.stem.split('-')[-1])
  for k in ['move','stable','undoOK','redoOK','pass']:r[k]=int(d[k])
  for k,fn in [('clipping',lambda x:x['clipped']),('collisions',lambda x:x['pairs']),('dom',lambda x:x['dom']['hits']),('overflow',lambda x:x['dom']['overflow']),('labels',lambda x:x['count'])]:
   r[k]=int(any(fn(x) for x in d['scan'].values()))
   if r[k] and k!='labels':print(f.stem,k,next((s,fn(x)) for s,x in d['scan'].items() if fn(x)))
  rows.append(r)
assert len(rows)==16
with open('results.csv','w',newline='') as out:
 w=csv.DictWriter(out,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
for k in list(rows[0])[3:]:
 print(k,[sum(r[k] for r in rows if r['arm']==arm) for arm in ('control','nudge')])
