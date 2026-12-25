from pathlib import Path
import json,csv,hashlib
read=lambda f:json.loads(f.read_text(encoding='utf8'))
rows=[]
for n in [278,280]:
 for p in sorted(Path(str(n)).glob('*.json')):
  name,k,_=p.name.split('.')
  d=read(p)
  digest=hashlib.sha256(Path('../research-'+str(n),'outputs',name+'.html').read_bytes()).hexdigest()
  def check(r):
   assert r['source']==digest and r['setup'] and not r['errors'] and not r.get('issue'),p
  check(d)
  row=dict(arm='control' if name.endswith('control') else str(n),name=name,field=k,firstCommitted=d['committed']['a'],defaultFirst=d['final']['a'],bothMarkers=all(d['stored']),secondApplied='unmeasured',source=digest)
  if name.endswith('nudge'):
   seed=read(Path('seeds-'+str(n))/p.name)
   check(seed)
   assert seed['final']['a'] and seed['stored']==d['stored']
  if n==280:
   sel=read(Path('selection')/p.name)
   check(sel)
   assert sel['target']=='b'
   row['secondApplied']=sel['outcome']
  rows.append(row)
assert len(rows)==24 and len({r['source'] for r in rows})==12
for arm in ['control','278','280']:
 for k in ['chat','note']:
  g=[r for r in rows if r['arm']==arm and r['field']==k]
  print(arm,k,len(g),[sum(r[key] for r in g) for key in ['firstCommitted','defaultFirst','bothMarkers']], [r['secondApplied'] for r in g])
with open('conflicts.csv','w',newline='') as h:
 w=csv.DictWriter(h,fieldnames=rows[0])
 w.writeheader()
 w.writerows(rows)
