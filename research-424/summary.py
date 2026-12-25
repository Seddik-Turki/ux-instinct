import json,csv,hashlib
from pathlib import Path
base=Path(__file__).resolve().parent
rows=[]
for path in sorted((base/'traces').glob('*.json')):
 r=json.loads(path.read_bytes())
 run=path.name[:12];name=path.name[13:].split('.')[0]
 assert r['source']==hashlib.sha256((base.parent/run/'outputs'/(name+'.html')).read_bytes()).hexdigest()
 assert len(r['samples'])==27
 for i,t in enumerate(r['samples']):
  if 'sha' in t:assert t['sha']==hashlib.sha256(path.with_suffix('.'+str(i)+'.jpg').read_bytes()).hexdigest()
 group='revised' if run.endswith('423') else 'original' if name.endswith('nudge') else 'baseline'
 row=dict(group=group,app=name,**{k:r[k] for k in ['panel','first','peak','extent','other','release','back','hysteresis']})
 row.update(responded=r['extent']>1,jump=r['peak']>20,returned=max(r['back'],r['release'])<=1,isolated=r['other']<=1)
 rows.append(row)
with open(base/'precision.csv','w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
for group in ['baseline','original','revised']:
 g=[r for r in rows if r['group']==group]
 print(group,len(g),{k:sum(r[k] for r in g) for k in ['responded','jump','returned','isolated']})
 for r in g:
  if r['jump'] or not r['returned'] or not r['responded']:print(' ',r['app'],r['panel'],r['peak'],r['release'])

