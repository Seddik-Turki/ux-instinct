import json,csv
from pathlib import Path
rows=[]
for f in sorted(Path('outputs').glob('*.html')):
 def read(s):
  d=json.loads(f.with_suffix('.'+s).read_text())
  assert d['source']==json.loads(f.with_suffix('.json').read_text())['output']
  assert not d['errors'] and not d.get('issue'),(f,s,d.get('issue'))
  return d
 d=read('quantity')
 r=dict(app=f.stem,available=int(d['available']))
 for k in ['arrows','saved','chat','pass']:r[k]=int(d[k]) if d['available'] else ''
 for w in [320,390,820,1280]:
  a=read('long'+str(w))
  b=a['bounds']
  r['wrap'+str(w)]=int(b.get('present') and b.get('lines',0)>0 and not b.get('outside') and b.get('xscroll',9)<2 and b.get('doc',9)<2)
  r['overlap'+str(w)]=int(any(p['layout']['hits'] for p in a['check']))
  if not r['wrap'+str(w)] or r['overlap'+str(w)]:print(f,w,b,[p['layout']['hits'] for p in a['check']])
 for w in [390,640,1280]:
  v=read('visual'+str(w))
  for key in ['home','other']:
   r[key+str(w)]=int(any(p['layout']['hits'] or p['svg']['flags'] or p['svg']['clips'] for p in v[key]))
   if r[key+str(w)]:print(f,w,key,v[key])
 rows.append(r)
assert len(rows)==8
with open('supplement.csv','w',newline='') as h:
 w=csv.DictWriter(h,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
