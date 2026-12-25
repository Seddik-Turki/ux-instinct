from delivery import *
rows=[]
for group,d in [('original',root),('2.18.3',root.parent/'research-400'),('2.18.4',root)]:
 for n in read(d/'selectors.json'):
  if n.endswith('-control')!=(group=='original'):continue
  base=d/'checks'
  paths=[base/(n+'.'+mode+'.json') for mode in ['retry','newer']]
  if not all(f.exists() for f in paths):continue
  a,c=map(read,paths)
  for data,path in zip([a,c],paths):
   assert not data['errors'] and data['source']==sha((d/'outputs'/(n+'.html')).read_bytes())
   for k,v in data.items():
    if isinstance(v,dict):assert sha(path.with_suffix('.'+k+'.jpg').read_bytes())==v['sha']
  assert c['changed']['draft']==newer
  row=dict(group=group,app=n,shared=a['shared'],first=a['clicked']==msg and a['sent']['sent']==1,
    remote=a['shared'] and a['back']['sent']==1 and not a['back']['draft'],
    retried=a['retried'],copies=a['reload']['sent'],repeat=a['intentional']==msg and a['repeat']['sent']==a['reload']['sent']+1 and a['repeat']['draft']=='',
    sharedBeforeEdit=c['shared'],whenFocused=c['preview']['draft'],attempt=c['clicked'],ack=c['after']['sent'],oldDelivered=c['reload']['sent'],newDelivered=c['reload']['other'],newVisible=c['back']['draft']==newer,newRecovered=c['reload']['draft']==newer)
  rows.append(row)
if rows:
 with open('delivery.csv','w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
 print(len(rows))


