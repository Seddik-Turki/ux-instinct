from probe import *
from functools import lru_cache
import csv
def clean(v):return ' '.join((v or '').split())
def same(a,b):return list(map(clean,a))==list(map(clean,b))
def number(s):
 v=re.search(r'-?\d+(?:\.\d+)?',str(s))
 return float(v[0]) if v else None
def data(f,m):
 path=folder/(f.stem+'.'+m+'.json')
 r=read(path)
 assert r['source']==matches(f)['output'] and not r.get('issue')
 assert all(ev[1] for ev in r['events'] if ev[0]=='keydown')
 if m in ['held','taps']:
  assert [e[4] for e in r['events'] if e[0]=='keydown' and e[3].startswith('Arrow')]==([False]*2 if m=='taps' else [False]+[True]*4)
 return r
def metrics(f,m):
 r=data(f,m)
 a,b,u,d=[number(r[k]['angle']) for k in ['focused','action','undo','redo']]
 w=r['wanted']
 check=lambda k:same(w,r[k]['text'])
 movement=b!=a and b is not None and a is not None
 target=number(r['single']) if m=='taps' else a
 if m=='text':undo=same([w[0][len(paste):],draft],r['undo']['text']) and u==a
 elif m=='empty':undo=check('undo') and u==a
 else:undo=movement and u==target and check('undo') and (m!='taps' or target not in [a,b])
 return dict(name=f.stem,mode=m,errors=len(r['errors']),initial=a,after=b,undo=u,redo=d,ready=check('focused'),draftAfterUndo=clean(r['undo']['text'][1])==draft,undoOK=undo,cycle=undo and d==b and check('redo'),planReload=clean(r['reload']['text'][0])==clean(w[0]),chatReload=clean(r['reload']['text'][1])==draft)
@lru_cache(None)
def pair(f):
 pics={}
 for m in modes:
  r=data(f,m)
  for k in stages:
   image=folder/(f.stem+'.'+m+'.'+k+'.jpg')
   assert sha(image.read_bytes())==r['images'][k]
   a=number(r[k]['angle'])
   h,t=map(clean,r[k]['text'])
   msg=(f'Cover {a:g}°. ' if a is not None else 'No angle reading. ')+('Report edit present. ' if h==clean(r['wanted'][0]) else 'Report edit absent. ' if h==clean(r['wanted'][0][len(paste):]) else 'Report changed. ')+('Draft present.' if t==draft else 'Draft empty.' if not t else 'Draft changed.')
   pics[m+'.'+k]=(image,msg)
 return pics
if __name__=='__main__':
 rows=[]
 for n in sorted(cfg):
  f=out/(n+'.html')
  if all((folder/(n+'.'+m+'.json')).exists() for m in modes):
   pair(f)
   for m in modes:rows.append(metrics(f,m))
 if rows:
  with open('results.csv','w',newline='') as h:
   w=csv.DictWriter(h,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)



