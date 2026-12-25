import hashlib,json,sys,csv
from pathlib import Path
read=lambda f:json.loads(f.read_text(encoding='utf8'))
rows=[]
for p in sorted(Path('.').glob('show*.json')):
 d=read(p)
 f=Path('../research-284/outputs')/(p.stem+'.html')
 assert d['source']==hashlib.sha256(f.read_bytes()).hexdigest() and not d.get('issue') and not d['errors']
 for key in ['before','adjacent','phone']:
  v=d[key]
  names=[g['text'].lower() for g in v['glyphs']]
  count=sum(any(t in s for s in names) for t in ['ember','cobalt','sunbeam'])
  rows.append(dict(name=p.stem,stage=key,drag=d['moved'],gap=round(d['gap'],3),names=count,hits=len(v['hits']),pairs=len(v['pairs']),mixed=len(v['mixed']),clipped=len(v['clipped']),overflow=v['overflow'],source=d['source']))
for name in sorted({r['name'] for r in rows}):
 g=[r for r in rows if r['name']==name]
 print(name,g[0]['drag'],g[0]['gap'],[r['names'] for r in g],sum(sum(r[k] for k in ['hits','pairs','mixed','clipped','overflow']) for r in g))
if '--partial' not in sys.argv:
 assert len(rows)==24 and len({r['source'] for r in rows})==8
 with open('labels.csv','w',newline='') as h:
  w=csv.DictWriter(h,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
