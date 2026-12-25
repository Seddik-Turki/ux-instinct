import json,statistics as stats
a={}
for k in ['base','fine','quick']:
 rows=json.load(open(k+'.json'));a[k]=[r['path'] for r in rows if not r['direction']]
 w=[]
 for side in ['left','right']:
  values=[x for r in rows if r['side']==side and r['direction'] for x in r['path'][1:41]]
  w.extend([values.count(i) for i in range(-10,11) if i])
 print(k,len([i for i in w if i]),stats.median(w),w)
assert a['base']==a['fine']==a['quick']
