from study import *
import csv
rows=[]
for f in sorted(out.glob('show*.html')):
 name=f.stem
 meta=read(f.with_suffix('.json'))
 assert sha(f.read_bytes())==meta['output']
 r=dict(name=name,model=meta['model'],arm=meta['arm'],source=meta['output'])
 def check(p):
  d=read(p)
  assert d['source']==r['source'] and not d.get('issue') and not d['errors'],(p,d.get('issue'),d['errors'])
  return d
 for k in ['row','hold','interrupt','reopen','reload','title']:
  d=check(f.with_suffix('.'+k))
  if k=='row':r['rowMoved']=bool(d.get('moved'))
  if k in ['interrupt','reopen']:assert d['setup']
  if k=='reload':
   r['drag']=d['valid']
   r['leaked']=d['leak']
  r[k]=d['ok']
 sizes=[check(root/'connected'/(name+'.'+str(w)+'.json')) for w in [568,667,720,844,915,1024,390]]
 for key,fn in [('center',lambda d:d.get('moved')),('noBlue',lambda d:not d['mask']['total']),('overlap',lambda d:d['layout']['hits']),('overflow',lambda d:d['layout']['overflow'])]:
  r[key]=sum(bool(fn(d)) for d in sizes)
 views=[check(root/'camera'/(name+'.'+v+'.json')) for v in ['Front','Right','Back','Left']]
 r['tracked']=sum(bool(d.get('track')) and not d['missing'] for d in views)
 r['screenRight']=sum(bool(d.get('right')) and not d['missing'] for d in views)
 r['opposite']=sum(bool(d.get('track')) and not d['missing'] and d['dx']<-2 and abs(d['dy'])<-d['dx'] for d in views)
 rows.append(r)
assert len(set(r['source'] for r in rows))==8
for arm in ['control','nudge']:
 g=[r for r in rows if r['arm']==arm]
 assert len(g)==4
 print(arm,{k:sum(x[k] for x in g) for k in list(g[0])[4:]})
with open('scores.csv','w',newline='') as h:
 w=csv.DictWriter(h,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
