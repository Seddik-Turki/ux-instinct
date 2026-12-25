import csv,json,hashlib,sys
from pathlib import Path
rows=[]
views=['Front','Right','Back','Left']
for f in sorted(Path('../research-284/outputs').glob('*.html')):
 for view in views:
  p=Path(f.stem+'.'+view+'.json')
  if not p.exists() and '--partial' in sys.argv:continue
  r=json.loads(p.read_text())
  assert not r.get('issue') and not r['errors'] and r['source']==hashlib.sha256(f.read_bytes()).hexdigest(),(p,r.get('issue'))
  assert view.lower() in r['view'].lower(),p
  delta=[round(y-x,4) for x,y in zip(r['initial'][1],r['final'][1])]
  outcome='uncertain' if not r.get('track') or not r.get('moved') else 'right' if r['right'] else 'left' if -r['dx']>max(2,abs(r['dy'])) else 'vertical' if abs(r['dy'])>max(2,abs(r['dx'])) else 'other'
  rows.append(dict(name=f.stem,arm=f.stem.split('-')[-1],view=view,result=outcome,dx=r.get('dx'),dy=r.get('dy'),x=delta[0],z=delta[1],source=r['source']))
for name in sorted(set(x['name'] for x in rows)):
 print(name,[(r['view'],r['result']) for r in rows if r['name']==name])
if '--partial' not in sys.argv:
 assert len(rows)==32 and len(set(r['source'] for r in rows))==8
 with open('views.csv','w',newline='') as h:
  w=csv.DictWriter(h,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
