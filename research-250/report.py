from pathlib import Path
import csv,json
def change(a,b):return [i for i in range(3) if a[i]!=b[i]]==[1]
keys=['selected','preview','resized','tiny']
rows=[]
for n in [218,227]:
 for f in sorted(Path(str(n)).glob('*.narrow')):
  x=json.loads(f.with_suffix('.fixed').read_text())
  y=json.loads(f.read_text())
  assert not any(d.get('issue') or d['errors'] or not d['trusted'] or d['start']!=d['selected'] for d in [x,y]),f
  def moves(d):return [change(d[a],d[b]) for a,b in zip(keys,keys[1:])]
  a,b=moves(x),moves(y)
  row=dict(study=n,app=f.stem,arm=f.stem.split('-')[-1],taps=all(a),rolled=all(b),miss=sum(v and not w for v,w in zip(a,b)),extra=sum(not v and w for v,w in zip(a,b)),releaseDrift=y['tiny']!=y['release'],match=all(y[k]==x[k] for k in keys+['release']),tapHistory=x['history'],rollHistory=y['history'],undoCount=len(y['undos']) if y['history'] else 0)
  rows.append(row)
  if not row['match'] or not row['rolled']:print(f,a,b,[y[k][1] for k in keys],[x[k][1] for k in keys])
for arm in ['control','nudge']:
 print(arm,{k:sum(r[k] for r in rows if r['arm']==arm) for k in list(rows[0])[3:-1]})
if len(rows)==16:
 with open('results.csv','w',newline='') as h:
  w=csv.DictWriter(h,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
