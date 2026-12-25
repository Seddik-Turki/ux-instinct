from pathlib import Path
import math,csv,json
rows=[]
for f in sorted(Path('shifts').glob('*.narrow')):
 for k,m in [('steady','shift'),('fixed','narrow')]:
  a,b=[json.loads(f.with_suffix('.'+q).read_text()) for q in [k,m]]
  for r,y in [(a,0),(b,52)]:
   assert not r['errors'] and not r.get('issue'),(f,r.get('issue'))
   for axis in ['x','y','width','height']:
    assert abs(r['afterBox'][axis]-r['beforeBox'][axis]-(y if axis=='y' else 0))<0.05,(f,r['beforeBox'],r['afterBox'])
  def delta(r):return round(math.dist(r['preview'][1],r['release'][1]),4)
  match=a['start']==b['start'] and a['preview']==b['preview'] and all(r['trusted'] and r['picked'] for r in [a,b])
  cancel=b['release']==b['start']
  rows.append(dict(preserved=int(match and not cancel and math.dist(a['release'][1],b['release'][1])<=.15),app=f.stem,arm=f.stem.split('-')[-1],mode=m,matched=int(match),still=delta(a),shift=delta(b),jump=int(match and not cancel and delta(b)>max(.75,delta(a)*3)),cancel=int(cancel and match),history=int(b['pass'])))
for row in rows:print(*row.values())
if len(rows)==14:
 for r in rows:r['rendered']=1
 for m in ('shift','narrow'):rows.append(dict(app='show1-astra-control',arm='control',mode=m,rendered=0))
 with open('shifts.csv','w',newline='') as h:
  w=csv.DictWriter(h,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
