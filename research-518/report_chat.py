from jobs import *
import csv,collections
one='Cue 8469';two='Cue 7591'
rows=[];issues=[]
for n,run,m,arm,f,r in jobs():
 if n==515:continue
 t={}
 for k in ['resize','keyboard','outside','room','insert','typing','same','replace','retype']:
  p=here/'chat'/f'{n}-{f.stem}-{k}.json'
  if not p.exists():continue
  if k=='room' and p.with_suffix('.manual').exists():p=p.with_suffix('.manual')
  x=read(p);assert r['output']==x['source']
  if x.get('issue') or x['errors']:
   issues.append([p.name,x.get('issue'),x.get('errors')]);continue
  t[k]=x
 row=dict(study=n,run=run,model=m,arm=arm)
 for k in ['resize','keyboard','outside','room','insert','typing','same','replace','retype']:
  row[k]=None
  if k not in t:continue
  x=t[k]
  if k=='resize':
   row[k]=all(x[i]['same'] and x[i]['focus'] and x[i]['reachable'] and not x[i]['overflow'] for i in '0123') and x['sent']==[True,1]
  elif k=='keyboard':row[k]=x['sent']==['',1,0]
  elif k=='outside':row[k]=x['sent']==[one,0,0]
  elif k=='room':
   a,b=('Loans','Installation') if n==509 else ('Food Court','Seed Exchange')
   row[k]=x[a]=='' and x[b]==one
  elif k in ('insert','typing'):row[k]=x['sent']==['',1,0] and x['history']==[two,'','',two,two]
  else:
   expect=one if k!='replace' else two
   sent=['',1,0] if k!='replace' else ['',0,1]
   target=sent if k=='same' else [expect,0,0]
   row[k]=x['hidden'] and x['shared']==one and x['intermediate']==(one if k=='same' else two) and x['before']==expect and x['after']==target and x['reopen']==target and (k=='same' or x.get('fresh')==sent)
 row['two_undo_grouped']=row.pop('typing')
 p=here/'chat'/f'{n}-{f.stem}-traverse.json'
 row['full_history']=None
 if p.exists():
  u=read(p)
  assert u['source']==r['output']
  row['full_history']=u.get('pass')
 rows.append(row)
with open('chat-results.csv','w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
Path('issues.json').write_text(json.dumps(issues))
print('issues',len(issues))
print(list(rows[0])[4:])
for n in (509,516):
 for arm in ('control','prior','nudge'):
  block=[r for r in rows if r['study']==n and r['arm']==arm]
  if block:print(n,arm,['%s/%s'%(sum(r[k] is True for r in block),sum(r[k]!=None for r in block)) for k in list(rows[0])[4:]])
