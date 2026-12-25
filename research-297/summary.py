import csv,json,hashlib
from pathlib import Path
def read(f):return json.loads(f.read_text(encoding='utf8'))
def digest(f):return hashlib.sha256(f.read_bytes()).hexdigest()
records=[]
seen=set()
for n in [295,297]:
 root=Path('../research-'+str(n))
 for r in csv.DictReader((root/'summary.csv').open()):
  name=r['name']
  f=root/'outputs'/(name+'.html')
  assert digest(f)==r['source']
  if n==297 and r['arm']=='control':
   assert r['source'] in seen
   continue
  assert r['source'] not in seen
  seen.add(r['source'])
  d=dict(build=name,version='none' if r['arm']=='control' else ('2.17.68' if n==295 else '2.17.69'),started=int(r.get('started')!='False'),source=r['source'])
  for k in ['chat','note']:
   d[k+'Alternative']=0
   if not d['started']:continue
   p=root/'conflicts'/(name+'.'+k+'.json')
   s=read(p)
   a=read(p.with_suffix('.choice'))
   assert s['source']==r['source'] and s['setup'] and a['seed']==digest(p)
   if n==297:
    a=read(p.with_suffix('.opposite'))
    assert a['source']==r['source'] and a['seed']==digest(p) and not a.get('issue') and not a['errors']
    assert a['before']!=a['selected'] and a['chosen'] and not a['default']
    assert set([a['before'],a['selected']])=={x+s['initial'] for x in ['Hazel 527 ','Birch 416 ']}
    if k=='note':assert a['ok']==(a['selected']==a['reopen'])
    else:assert a['ok']==(a['copies']==1 and not a['wrong'])
   else:assert not a['chosen'] and not all(s['stored'])
   d[k+'Alternative']=int(a['ok'])
  for k in ['peer','offline','focus','repeat']:d[k]=int(r[k]=='True')
  records.append(d)
assert len(records)==12
with open('unique.csv','w',newline='') as h:
 w=csv.DictWriter(h,fieldnames=list(records[0]))
 w.writeheader()
 w.writerows(records)
for v in ['none','2.17.68','2.17.69']:
 g=[r for r in records if r['version']==v]
 assert len(g)==4
 print(v,{k:sum(r[k] for r in g) for k in g[0] if isinstance(g[0][k],int)})
