from score import *
from statistics import mean
import audit
assert len(cfg)==8
summary=[]
for n in sorted(cfg):
 row=outcome(n)
 assert len(row)==26
 doc=audit.score(n);assert len(doc)==20
 row.update(doc)
 def readcheck(tag):
  d=read(dest/(n+'.'+tag+'.json'))
  assert not d['errors'] and d['source']==matches(out/(n+'.html'))['output']
  return d
 a=readcheck('orbit');o=readcheck('oblique');b=readcheck('blur')
 row['orbitIsolation']=all(same(a['side']['angles'],a[k]['angles']) for k in ['turned','back'])
 row['obliqueMotion']=abs(o['aim']['angles'][1]-o['pivot']['angles'][1])>2
 row['obliqueCancel']=row['obliqueMotion'] and same(o['aim']['angles'],o['cancel']['angles'])
 row['eligible']=b['setup']
 row['blurRedo']=all(b.get(k) for k in ('setup','focusLost','moved','restored','redoRestored','persisted','text')) if b['setup'] else None
 row['hidden']=b.get('hidden')
 row['overflow']=any(w['overflow']>1 for w in read(root/'survey'/(n+'.json')).values())
 summary.append(row)
with open('summary.csv','w',newline='') as h:
 w=csv.DictWriter(h,fieldnames=list(summary[0]));w.writeheader();w.writerows(summary)
for a in ['control','nudge']:
 rows=[r for r in summary if r['arm']==a]
 print(a,{k:sum(r[k] is True for r in rows) for k in rows[0] if type(rows[0][k])==bool or k=='blurRedo'})

