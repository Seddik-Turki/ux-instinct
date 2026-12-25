from pathlib import Path
import json,csv,hashlib
rows=[]
for f in sorted(Path('.').glob('show*.json')):
 r=json.loads(f.read_text())
 name=f.name.split('.')[0]
 assert hashlib.sha256((Path('../research-284/outputs')/(name+'.html')).read_bytes()).hexdigest()==r['source']
 if r.get('issue') or r['errors']:print(f,r.get('issue'),r['errors'][:1])
 d=dict(build=name,w=r['width'],h=r['height'],target=r.get('target'),nudge=bool(r.get('nudged')),issue=bool(r.get('issue') or r['errors']))
 for k in ['hits','mixed','pairs','clipped','overflow','crop','occluded']:d[k]=bool(r.get(k))
 d['names']=sum(any(x in t['text'].lower() for t in r.get('glyphs',[])) for x in ['ember','cobalt','sunbeam'])
 if not d['nudge'] or any(d[k] for k in ['hits','mixed','pairs','clipped']):print(f.name,d['target'],d['nudge'],d['names'],[k for k in ['hits','mixed','pairs','clipped'] if d[k]])
 rows.append(d)
for arm in ['control','nudge']:
 g=[d for d in rows if d['build'].endswith(arm)]
 print(arm,len(g),{k:sum(x[k] for x in g) for k in list(rows[0])[4:-1]},'all names',sum(x['names']==3 for x in g))
if len(rows)==32:
 with open('short.csv','w',newline='') as h:
  w=csv.DictWriter(h,fieldnames=list(rows[0]))
  w.writeheader()
  w.writerows(rows)
