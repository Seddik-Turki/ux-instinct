from restart import *
rows=[]
for key,model,_ in plan:
 for arm in ['control','previous','revised']:
  n=key+'-'+model.split('-')[-1]+'-'+('control' if arm=='control' else 'nudge')
  base=older if arm=='previous' else root
  path=(root/'earlier' if arm=='previous' else dest)/(n+'.restart.json')
  if not path.exists():continue
  r=read(path)
  assert r['source']==matches(base/'outputs'/(n+'.html'))['output'] and not r['errors']
  for k in stages:assert sha(path.with_suffix('.'+k+'.jpg').read_bytes())==r[k]['sha']
  assert 'Clay 52' in r['draft']['draft']
  rows.append(dict(app=n,condition=arm,clear=not r['send']['draft'],typing=r['draft']['draft']=='Clay 52',reopen=r['return']['draft']=='Clay 52',connected=r['online']['draft']=='Clay 52',first=r['final']['first'],second=r['final']['second'],empty=not r['final']['draft']))
if rows:
 with open('queue.csv','w',newline='') as h:
  w=csv.DictWriter(h,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
 for r in rows:print(*r.values())
