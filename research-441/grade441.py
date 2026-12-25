from carry import *
def load_trial(n,m):
 path=base/(n+'.'+m+'.json')
 t=read(path)
 assert t['source']==matches(out/(n+'.html'))['output'] and not t['errors'] and t['method']==m and t['app']==n
 for k in steps+(['inherited'] if m=='competing' else []):
  if k=='away' and m!='competing':
   assert t[k] is None
   continue
  assert sha(path.with_suffix('.'+k+'.jpg').read_bytes())==t[k]['image']
  assert t[k]['focus'][:2]==[False,True],(n,m,k,t[k]['focus'])
 e=t['events']
 assert all(x[1] for x in e)
 assert sum(x[0]=='pointerdown' for x in e)==(1 if m=='wait' else 2)
 assert sum(x[0]=='pointerup' for x in e)==(1 if m=='wait' else 2)
 assert [x[2] for x in e if x[0]=='keydown' and x[2] not in ['Control','Shift']]==(['z','Escape','z'] if m=='escape' else ['z','z'])
 if m in ['switch','competing']:
  assert t['hidden']
  last=max(i for i,x in enumerate(e) if x[0]=='pointerdown')
  up=max(i for i,x in enumerate(e) if x[0]=='pointerup')
  assert [x[-1] for x in e[last:up] if x[0]=='visibilitychange']==[True,False]
 return t
def grade(n,m):
 t=load_trial(n,m)
 a={k:v['angles'] for k,v in t.items() if k in steps+['inherited'] and v}
 i=cfg[n].get('idx',0);j=1-i
 start=a['start'];moved=a['move']
 assert abs(start[i]-moved[i])>1 and start[j]==moved[j],(n,m,'first')
 assert a['undo']==start,(n,m,'undo')
 if m!='wait':
  assert abs(start[i]-a['drag'][i])>1 and start[j]==a['drag'][j],(n,m,'second')
 else:assert a['drag']==start
 want=start.copy()
 if m=='competing':
  assert start==a['inherited'] and a['away'][i]==start[i] and abs(a['away'][j]-start[j])>1
  want[j]=a['away'][j]
 completed=want.copy();completed[i]=moved[i]
 baseline=load_trial(n,'wait')
 assert baseline['start']['angles']==start and baseline['move']['angles']==moved
 available=baseline['redo']['angles']==baseline['reopen']['angles']==moved
 return dict(app=n,arm=n.split('-')[-1],method=m,baseline=available,visible=a['return']==want,lateRelease=a['release']==want,redone=a['redo']==completed,reopened=a['reopen']==completed,localRedo=a['redo'][i]==a['reopen'][i]==moved[i],remote=a['redo'][j]==a['reopen'][j]==want[j],complete=all(a[k]==v for k,v in [('return',want),('release',want),('redo',completed),('reopen',completed)]))
if __name__=='__main__':
 rows=[]
 for n in cfg:
  if n.endswith('control'):continue
  for m in paths:
   if (base/(n+'.'+m+'.json')).exists():rows.append(grade(n,m))
 if rows:
  with (base/'scores.csv').open('w',newline='') as h:
   w=csv.DictWriter(h,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
  for arm in ['prior','nudge']:
   for m in paths:
    rr=[r for r in rows if r['arm']==arm and r['method']==m]
    print(arm,m,len(rr),[sum(r[k] for r in rr) for k in list(rows[0])[3:]])
