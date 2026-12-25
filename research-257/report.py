from common import *
import csv,math
rows=[]
for f in sorted(out.glob('show*.html')):
 meta=matches(f)
 if not f.with_suffix('.narrow').exists():continue
 c,l,t,a,b=[read(f.with_suffix('.'+k)) for k in ['canvas','list','name','fixed','narrow']]
 for r in [a,b,c,l,t]:
  assert meta['output']==r['source']
  assert not r.get('errors') and not r.get('issue'),(f,r.get('issue'),r['errors'])
 def gap(r,key='release',start='preview'):return round(math.dist(r[key][1],r[start][1]),4)
 u,d=gap(a),gap(b)
 match=all(r['trusted'] and r['picked'] for r in [a,b]) and a['start']==b['start'] and a['preview']==b['preview']
 cancel=b['start']==b['release']
 layout=read(f.with_suffix('.layout'))
 labels=[read(f.with_suffix('.labels'+str(w))) for w in (320,390,768,1280) if f.with_suffix('.labels'+str(w)).exists()]
 flags=[(j,k) for j,x in enumerate(labels) for k in ['initial','selected','moved'] if k in x and (x[k]['pairs'] or x[k]['clipped'])]
 row=dict(name=f.stem,arm=meta['arm'],model=meta['model'],canvasMove=int(c['picked']),listMove=int(l['picked']),canvas=int(c['pass']),inventory=int(l['pass']),both=int(c['pass'] and l['pass']),text=int(t['pass']),matched=int(match),fixed=u,narrow=d,jump=int(match and not cancel and d>max(.75,3*u)),cancel=int(cancel and match),history=int(b['pass']),htmlWarnings=sum(bool(x['hits'] or x['overflow']) for x in layout.values()),canvasWarnings=len(flags),labelsTested=sum(x.get(k,{}).get('count',0)>0 for x in labels for k in ['initial','selected','moved']))
 print(f.stem,[v for v in list(row.values())[3:]])
 rows.append(row)
for arm in ['control','nudge']:
 g=[r for r in rows if r['arm']==arm]
 if g:print(arm,len(g),{k:sum(r[k] for r in g) for k in list(g[0])[3:] if k not in ['fixed','narrow']})
if len(rows)==7:
 assert all(r['name']!='show1-astra-control' for r in rows)
 for r in rows:r['rendered']=1
 rows.append(dict(name='show1-astra-control',arm='control',model='gpt-6.3-astra',rendered=0))
 with open('results.csv','w',newline='') as h:
  w=csv.DictWriter(h,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
