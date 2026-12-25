from pathlib import Path
import json,csv,sys
modes=['early','late']
steps=['before','edited','undo','redo','final']
def read(f):return json.loads(f.read_text(encoding='utf8'))
def present(d):
 def row(x):return [t if x[k] else 'Absent' for k,t in [('prefix','Pollen'),('suffix','Cedar 852'),('draft','Signal 419')]]
 return [row(dict(prefix=d['first'],suffix=False,draft=d['typed']))]+[row(d[k]) for k in steps]
def trial(n,name,m):
 d=read(Path(str(n),name+'.'+m))
 if n==244 and name=='show1-astra-control':
  assert not d['setup']
  d=read(Path('retry244',name+'.'+m))
 ref=read(Path('../research-'+str(n),'outputs',name+'.json'))
 assert d['source']==ref['output'] and not d['errors'] and not d.get('issue'),(n,name,m,d.get('issue'),d['errors'])
 return d
if __name__=='__main__':
 rows=[]
 for n in [234,244]:
  for m in modes:
   for f in sorted(Path(str(n)).glob('*.'+m)):
    d=trial(n,f.stem,m)
    assert d['setup'],f
    rows.append(dict(group=n,name=f.stem,arm=f.stem.split('-')[-1],mode=m,current=d['before']['prefix'],history=d['history'],notice=d['notice'],**d['final'],both=d['both']))
 for m in modes:
  for arm in ['control','nudge']:
   g=[d for d in rows if d['mode']==m and d['arm']==arm]
   print(m,arm,len(g),*[sum(x[k] for x in g) for k in ['current','history','notice','prefix','suffix','body','draft','both']])
 if len(rows)==32:
  with open('results.csv','w',newline='') as h:
   w=csv.DictWriter(h,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
