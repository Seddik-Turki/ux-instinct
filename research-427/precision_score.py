from fine import *
rows=[]
for n in cfg:
 for side in ['left','right']:
  i=int(side=='right')
  for axis in ('','up'):
   test=[dest/(n+'.'+k+axis+side+'.json') for k in ('fine','coarse')]
   if any(not p.exists() for p in test):continue
   z,c=map(read,test)
   assert z['grip']==c['grip']==grips[n][side][:2]
   assert z['start']['angles']==c['start']['angles']
   for path,r in zip(test,[z,c]):
    assert r['source']==matches(out/(n+'.html'))['output'] and not r['errors']
    for k in fineKeys:assert sha(path.with_suffix('.'+k+'.jpg').read_bytes())==r[k]['sha']
    assert all(len(t)==80 for t in r['paths'].values())
   a=z['start']['angles'][i]
   fine=[v[i]-a for path in z['paths'].values() for v in path[:40]]
   coarse=[v[i]-a for path in c['paths'].values() for v in path[:40]]
   def widths(values):
    return sorted(sum(abs(v-t)<.49 for v in values) for t in range(-10,11) if t)
   def median(v):return (v[9]+v[10])/2
   rows.append(dict(app=n,side=side,axis='vertical' if axis else 'horizontal',
    raw=c['coverage'],adjust=z['coverage'],same=fine==coarse,typical=median(widths(fine)),ordinary=median(widths(coarse)),
    excursion=round(max(map(abs,fine)),2),ordinaryExcursion=round(max(map(abs,coarse)),2),retrace=z['retrace'],isolated=z['isolated'],text=z['text'],escape=z['canceled']))
if rows:
 with open('precision.csv','w',newline='') as h:
  w=csv.DictWriter(h,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
 for r in rows:print(*list(r.values())[:9])

