from check import *
diag=here/'deliveries'
method_labels={'click':'Click Send','enter':'Press Enter'}
phases={'typed':'Type Order 84','restore':'Reopen','send':'Try sending','later':'Type Next 95','undo':'Undo','again':'Undo again','redo':'Redo','reopen':'Reopen again'}
def checked_send(f,m):
 path=diag/(f.stem+'.'+m+'.json')
 r=read(path)
 assert r['source']==matches(f)['output'] and r['method']==m and r['app']==f.stem and not r['errors'],(f,m)
 assert r['typed']['value']=='Order 84' and r['typed']['count']==0
 recovered=r['restore']['value']=='Order 84'
 sent=recovered and r['send']['value']=='' and r['send']['count']==1
 assert [k for k in phases if k in r]==[k for k in phases if k in ('typed','restore','reopen') or (k=='send' and recovered) or sent]
 replay={}
 for k in phases:
  key=m+'.'+k
  if k not in r:
   replay[key]=(None,'Draft missing after reopening.' if not recovered else 'Enter inserted a newline. No new draft was typed.' if m=='enter' and chr(10) in r['send']['value'] else 'Send did not add one message and clear the draft. No new draft was typed.')
   continue
  image=path.with_suffix('.'+k+'.jpg')
  x=r[k]
  assert x['image']==sha(image.read_bytes())
  text=x['value'].replace(chr(10),' ↵ ')
  replay[key]=(image,f"Draft · {text or 'empty'} · Order 84 in thread ×{x['count']}")
 row=dict(app=f.stem,delivered=bool(sent and r['reopen']['count']==1),arm=f.stem.split('-')[-1],method=m,control=r['type'],restored=recovered,sent=sent if recovered else None,newline=bool(recovered and chr(10) in r['send']['value']),persisted=r['reopen']['count']==1 if sent else None,resurfaced=any('Order 84' in r[k]['value'] for k in ['undo','again','redo','reopen']) if sent else None,cycle=all(r[k]['count']==1 and r[k]['value']==v for k,v in zip(['later','undo','again','redo','reopen'],['Next 95','','','Next 95','Next 95'])) if sent else None)
 return row,replay
if __name__=='__main__':
 rows=[]
 for n in cfg:
  for m in method_labels:
   if (diag/(n+'.'+m+'.json')).exists():rows.append(checked_send(out/(n+'.html'),m)[0])
 if rows:
  with (diag/'summary.csv').open('w',newline='') as h:
   w=csv.DictWriter(h,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
  for a in ['control','prior','nudge']:
   for m in method_labels:
    rr=[r for r in rows if r['arm']==a and r['method']==m]
    print(a,m,len(rr),[sum(bool(r[k]) for r in rr) for k in ['delivered','restored','sent','newline','persisted','resurfaced','cycle']])

