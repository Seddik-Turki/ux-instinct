from pathlib import Path
import json,hashlib,csv,sys
read=lambda f:json.loads(f.read_text(encoding='utf8'))
rows=[]
for kind,n,flags in [('cold',218,['pass','history','wrong']),('prior',218,['pass','history','wrong']),('intentional',219,['cleared','delivered','private','pass'])]:
 group=[]
 for f in sorted(Path('.').glob('show*.'+kind)):
  r=read(f)
  source=Path('../research-'+str(n)+'/outputs/'+f.stem+'.html')
  assert hashlib.sha256(source.read_bytes()).hexdigest()==r['source']
  if r.get('issue') or r['errors']:
   print(f,r.get('issue','')[:85])
   if 'partial' in sys.argv:continue
   raise AssertionError(f)
  if n==219:
   r['delivered']=all(r[k][1]==2 for k in ['online','again','reopen'])
   r['private']=all(r[k][0]=='Private 903' and not r[k][2] for k in ['online','again','reopen'])
  group.append(dict(kind=kind,build=f.stem,arm=f.stem.split('-')[-1],**{k:r[k] for k in flags}))
 if 'partial' not in sys.argv:assert len(group)==8
 for arm in ['control','nudge']:
  g=[r for r in group if r['arm']==arm]
  print(kind,arm,len(g),{k:sum(r[k] for r in g) for k in flags})
 rows+=group
if 'partial' not in sys.argv:
 with open('results.csv','w',newline='') as stream:
  w=csv.DictWriter(stream,fieldnames=list(dict.fromkeys(k for d in rows for k in d)))
  w.writeheader()
  w.writerows(rows)
