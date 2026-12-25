from pathlib import Path
import json,csv,hashlib
rows=[]
for f in sorted(Path('frames').glob('*.json')):
 d=json.loads(f.read_text())
 assert not d['errors'] and d['source']==hashlib.sha256((Path('../research-488/outputs')/(d['app']+'.html')).read_bytes()).hexdigest()
 for i,k in enumerate(['left','right']):
  t=d[k];a=t['before'];b=t['after']
  assert hashlib.sha256(f.with_suffix('.'+k+'View.jpg').read_bytes()).hexdigest()==d[k+'View']
  rows.append(dict(app=d['app'],width=d['w'],side=k,tabs=t['tabs'],over=d['over'],change=b[i]>a[i] and b[1-i]==a[1-i],restored=t['back']==a,focused=t['start']['focus'] and t['end']['focus'],visible=all(t['start']['points']+t['end']['points']),outline=t['end']['ring']!='0px none rgb(0, 0, 0)' and ' none ' not in t['end']['ring']))
assert len(rows)==64
with open('score.csv','w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
for group in ['control','prior']:
 a=[r for r in rows if r['app'].endswith(group)]
 print(group,len(a),min(r['tabs'] for r in a),max(r['tabs'] for r in a),{k:sum(r[k] for r in a) for k in list(a[0])[4:]})
for r in rows:
 if r['over'] or not all(list(r.values())[5:-1]):print(r)
