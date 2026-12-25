import csv,json,measure,hashlib,importlib.util
from pathlib import Path
root=measure.root
def first():
 spec=importlib.util.spec_from_file_location('first',root/'first-pass/route.py')
 m=importlib.util.module_from_spec(spec)
 spec.loader.exec_module(m)
 return m
mods=[measure.load(50),first(),measure.load(57)]
sets={}
for n in ['unseen','external','briefs','challenge']:
 rows=[]
 for i,(target,p) in enumerate(json.loads((root/(n+'.json')).read_text(encoding='utf8'))):
  versions=[]
  for m in mods:
   ids,body=m.select(p)
   assert len(ids)<=4 and len(body)<=1450
   versions.append(dict(ids=ids,body=body,match=(target.lstrip('!') in ids)==(target[0]!='!')))
  rows.append(dict(id=i+1,target=target,brief=p,versions=versions))
 sets[n]=rows
 for j in range(3):
  print(n,j,[sum(r['versions'][j]['match'] for r in rows if r['target'].startswith('!')==neg) for neg in [False,True]], max(len(r['versions'][j]['body']) for r in rows))
 if n in ('unseen','external'):
  assert json.loads((root/(n+'-response.json')).read_text(encoding='utf8'))['router']==hashlib.sha256(Path(mods[1 if n=='external' else 2].__file__).read_bytes()).hexdigest()
  for j,fn in [(0,n+'-50.csv'),(2,n+'-57.csv')]+([(1,'first-pass/external-57.csv')] if n=='external' else []):
   with (root/fn).open(encoding='utf8') as f:
    checks=list(csv.DictReader(f))
    assert len(rows)==len(checks)
    for a,b in zip(rows,checks):
     v=a['versions'][j]
     assert a['brief']==b['brief'] and v['match']==(b['met']=='True') and ','.join(v['ids'])==b['ids']
(root/'scores.json').write_text(json.dumps(sets,indent=2),encoding='utf8')
(root/'Compare.html').write_text((root/'lab.html').read_text(encoding='utf8').replace('DATA_HERE',json.dumps(sets).replace('<',r'\u003c')),encoding='utf8')
