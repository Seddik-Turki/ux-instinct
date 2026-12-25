import json,csv,hashlib
from pathlib import Path
rows=[]
for f in sorted(Path('outputs').glob('*.html')):
 if f.stem=="show2-sol-nudge":continue
 for width in [320,390,600,768,1280]:
  d=json.loads(f.with_suffix('.fit'+str(width)).read_text())
  assert hashlib.sha256(f.read_bytes()).hexdigest()==d['source'] and not d.get('issue') and not d['errors'],(f,width,d.get('issue'))
  for k in ['note','chat']:
   q=d[k]
   rows.append(dict(name=f.stem,width=width,editor=k,**q))
assert len(rows)==70
with open('fit.csv','w',newline='') as h:
 w=csv.DictWriter(h,fieldnames=list(rows[0]))
 w.writeheader()
 w.writerows(rows)
for arm in ['control','nudge']:
 g=[r for r in rows if r['name'].endswith(arm)]
 print(arm,len(g),{k:sum(bool(r[k]) for r in g) for k in ['arrow','fits','hits','overflow','inside']})
