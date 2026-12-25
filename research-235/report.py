from pathlib import Path
import hashlib,json,csv
rows=[]
for n in (218,227):
 for f in sorted(Path('../research-'+str(n)+'/outputs').glob('*.html')):
  row={'study':n,'build':f.stem,'arm':f.stem.split('-')[-1]}
  for mode in ['cross','fromTitle','text']:
   r=json.loads(Path(str(n),f.stem+'.'+mode).read_text())
   assert not r.get('issue') and not r['errors'] and hashlib.sha256(f.read_bytes()).hexdigest()==r['source']
   for key,v in r.items():
    if type(v)==bool:row[mode+' '+key]=v
  rows.append(row)
assert len(rows)==16
with open('results.csv','w',newline='') as stream:
 w=csv.DictWriter(stream,fieldnames=rows[0])
 w.writeheader()
 w.writerows(rows)
for arm in ('control','nudge'):
 group=[r for r in rows if r['arm']==arm]
 print(arm,{k:sum(r[k] for r in group) for k in list(rows[0])[3:]})
for n in (218,227):
 for arm in ('control','nudge'):
  group=[r for r in rows if r['arm']==arm and r['study']==n]
  print(n,arm,'movers',sum(r['cross moved'] for r in group),'stale moved',sum(not r['fromTitle quiet'] for r in group))
