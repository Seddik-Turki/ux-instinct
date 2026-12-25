from study import *
import csv
rows=[]
for f in sorted(out.glob('show*.html')):
 d=read(f.with_suffix('.repeat'))
 assert d['source']==sha(f.read_bytes()) and d['source']==read(f.with_suffix('.json'))['output']
 assert not d['errors'] and not d.get('issue'),(f,d.get('issue'))
 rows.append(dict(build=f.stem,arm=f.stem.split('-')[-1],firstEmpty=d['send1']['value']=='',focus=d['send1']['focused'],secondEnabled=not d.get('blocked'),firstConnection=d['online']['visible'],secondConnection=d['twice']['visible'],reopen=d['fresh']['visible'],draft=d['clean'],ok=d['ok']))
assert len(rows)==8
with open('repeats.csv','w',newline='') as h:
 w=csv.DictWriter(h,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
for arm in ['control','nudge']:
 g=[r for r in rows if r['arm']==arm]
 print(arm,{k:sum(x[k] for x in g) for k in ['firstEmpty','focus','secondEnabled','draft','ok']})
