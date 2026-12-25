from motion import *
def same(a,b):
 return all(abs(x-y)<0.05 for x,y in zip(a,b))
def outcome(n):
 row=dict(app=n)
 for m in list(motion)+['retry','newer']:
  path=dest/(n+'.'+m+'.json')
  if not path.exists():continue
  r=read(path)
  assert r['source']==matches(out/(n+'.html'))['output']
  assert not r['errors'],(n,m,r['errors'])
  for k,v in r.items():
   if type(v)==dict:assert v['sha']==sha(path.with_suffix('.'+k+'.jpg').read_bytes())
  if m=='retry':
   row.update(shared=r['shared'],remote=r['shared'] and r['back']['sent']==1 and not r['back']['draft'],stale=r['retried'],single=r['reload']['sent']==1,repeat=r['repeat']['sent']==r['reload']['sent']+1)
  elif m=='newer':
   row.update(olderClick=r['clicked'],ack=r['after']['sent'],delivered=r['reload']['sent'],unexpected=r['reload']['other'],preserved=r['reload']['draft']=='Try the lighter shade.')
  else:
   idx=int(m!='lower')
   a={k:r[k]['angles'] for k in motion[m]}
   v={k:r[k]['values'] for k in motion[m]}
   if m=='keys':
    row.update(arrow=not same(a['start'],a['step']) and abs(a['start'][0]-a['step'][0])<0.05,held=not same(a['step'],a['repeat']) and same(a['step'],a['undo']) and same(a['repeat'],a['redo']),keyText=all(x==v['start'] for x in v.values()))
   else:
    moved=abs(a['move'][idx]-a['start'][idx])>2
    committed=abs(a['commit'][idx]-a['fresh'][idx])>2
    row.update({m+'Moves':moved,m+'Isolated':moved and abs(a['move'][1-idx]-a['start'][1-idx])<0.05,m+'Cancel':moved and all(same(a['start'],a[k]) for k in ('cancel','release','reload')),m+'Commit':committed,m+'History':committed and same(a['undo'],a['fresh']) and same(a['redo'],a['commit']),m+'Text':all(x==v['start'] for x in v.values())})
 return row
if __name__=='__main__':
 rows=list(map(outcome,cfg))
 with open('motion.csv','w',newline='') as h:
  w=csv.DictWriter(h,fieldnames=list(dict.fromkeys(k for r in rows for k in r)));w.writeheader();w.writerows(rows)
 for r in rows:print(r['app'],len(r),[k for k,v in r.items() if v is False and k!='stale'])

