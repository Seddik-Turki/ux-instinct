from books import drafts,markers,base as bookdir
from more import *
from more import pair as original
groups['covers']=[('home','Tidal Atlas'),('other','Orchard Ledger'),('winter','Winter Almanac'),('back','Back to Atlas')]
groups['books']=[('write0','Start Atlas'),('write1','Start Orchard'),('return0','Revisit Atlas'),('fresh0','Reopen Atlas'),('sent0','Send to Atlas'),('fresh1','Reopen Orchard'),('sent1','Send to Orchard'),('final0','Check Atlas'),('final1','Check Orchard')]
def checks(f):
 r=read(bookdir/(f.stem+'.json'))
 assert r['source']==matches(f)['output']
 result=dict(app=f.stem,errors=len(r['errors']),isolatedStart=not r['before1'],onReturn=r['return0']['draft']==drafts[0])
 for i in range(2):
  a=r['fresh'+str(i)];d=r['final'+str(i)]
  result['draft'+str(i)]=a['draft']==drafts[i]
  result['separate'+str(i)]=a['draft']!=drafts[1-i] and a['counts']==[0,0]
  result['note'+str(i)]=all(markers[i].strip() in (q['report'] or '') and markers[1-i].strip() not in q['report'] for q in [a,d])
  result['sent'+str(i)]=all(not q['draft'] and q['counts']==[1-i,i] for q in [r['sent'+str(i)],d])
 return result
@lru_cache(None)
def pair(f):
 failure=read(root/'failures.json').get(f.stem)
 if failure:
  r=read(root/'layout'/(f.stem+'.json'))
  assert r['errors']==[failure] and r['source']==matches(f)['output']
  pics={}
  for m,steps in groups.items():
   for k,label in steps:
    sz=k if m=='layout' else '1280'
    path=root/'layout'/(f.stem+'.'+sz+'.jpg')
    assert sha(path.read_bytes())==r['views'][sz]['image']
    pics[m+'.'+k]=(path,'The app stopped during startup. Showing the opening screen. This interaction could not run.')
  return pics
 pics=original(f).copy()
 blocked=cfg[f.stem].get('blockedChat')
 if not blocked:
  r=read(bookdir/(f.stem+'.json'))
  checks(f)
 for k,label in groups['books']:
  if blocked:
   pics['books.'+k]=pics['message.reopened']
   continue
  i=int(k[-1]);state=r[k]
  path=bookdir/(f.stem+'.'+k+'.jpg')
  assert sha(path.read_bytes())==state['sha']
  t=state['draft']
  msg=('Atlas. ' if i==0 else 'Orchard. ')+('Its draft is present. ' if t==drafts[i] else 'Composer empty. ' if not t else 'Other commission’s draft. ' if t==drafts[1-i] else 'Draft differs. ')
  if k.startswith(('return','fresh','final')):
   msg+='Report edit '+('present. ' if markers[i].strip() in (state['report'] or '') else 'absent. ')
  if k.startswith('sent') and r['fresh'+str(i)]['retype']:msg+='Retyped before Send. '
  msg+=f"Sent here {state['counts'][i]}. From other book {state['counts'][1-i]}."
  pics['books.'+k]=(path,msg)
 b=read(root/'bindings'/(f.stem+'.json'))
 assert b['source']==matches(f)['output']
 for k,label in groups['covers']:
  path=root/'bindings'/(f.stem+'.'+k+'.jpg')
  assert sha(path.read_bytes())==b[k]['sha']
  pics['covers.'+k]=(path,label+'. Opening angle '+str(b[k]['angle'])+'°.')
 return pics
if __name__=='__main__':
 rows=[checks(out/(n+'.html')) for n in cfg if (bookdir/(n+'.json')).exists()]
 if rows:
  with open('books.csv','w',newline='') as h:
   w=csv.DictWriter(h,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
  for row in rows:print(row['app'],[k for k,v in row.items() if v is False])

