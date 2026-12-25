from pathlib import Path
import json,hashlib,csv,sys
connected="--connected" in sys.argv
rows=[]
for p in sorted(Path('connected' if connected else '.').glob('show*.json')):
 name=p.name.split('.')[0]
 r=json.loads(p.read_text())
 assert r['source']==hashlib.sha256((Path('../research-284/outputs')/(name+'.html')).read_bytes()).hexdigest()
 assert not r.get('issue') and not r['errors'],p
 m=r['mask']
 assert m['open']+sum(m['blocked'].values())==m['inside']<=m['total']
 rows.append(dict(build=name,width=r['width'],height=r['height'],area=m['total'],open=m['open'],square=m['best'],clear=bool(m['center'] and m['center'][2]),moved=bool(r.get('moved')),hitBy=json.dumps(m['blocked'])))
for arm in ['control','nudge']:
 g=[x for x in rows if x['build'].endswith(arm)]
 if g:print(arm,len(g),sum(x['clear'] for x in g),sum(x['moved'] for x in g),min(x['square'] for x in g))
for x in rows:
 if not x['moved'] or x['square']<8:print(x)
if len(rows)==56:
 with open('connected.csv' if connected else 'reach.csv','w',newline='') as h:
  w=csv.DictWriter(h,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
