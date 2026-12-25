from metrics import *
import modifier
rows=[]
for n in cfg:
 f=out/(n+'.html')
 d=compare(n)
 for k in modifier.variants:
  r,p=modifier.data(f,k)
  d[k+'Prevented']=r['events'][0][-1]
  d[k+'Cancelable']=r['events'][0][3]
  d[k+'Pose']=all(r[s]['angles']==r['focus']['angles'] for s in modifier.stops)
  d[k+'Focus']=r['focus']['page'][-1]
 if not d['matched']:
  for col in ['cleanWheel','cleanSteady','cancelOnWheel','addedJump','responsive','other']:d[col]=None
 rows.append(d)
with open('summary.csv','w',newline='') as h:
 w=csv.DictWriter(h,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
for arm in ['control','prior','nudge']:
 print(arm,[(r['app'],r['matched'],r['addedJump'],r['plainPrevented'],r['ctrlPrevented']) for r in rows if r['arm']==arm])
