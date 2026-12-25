from run import *
def trace(n,m,u):
 path=folder/f"{n}.{m}.{u}.json"
 r=read(path)
 assert r['app']==n and r['source']==matches(out/(n+'.html'))['output'] and r['mode']==m and r['undo']==(u=='undo') and not r['errors']
 assert all(sum(not hidden for hidden in vis)==1 for vis in r['focus'])
 for k in steps:assert sha(path.with_suffix('.'+k+'.jpg').read_bytes())==r[k]['image']
 return r
def grade(n,m):
 if not all((folder/f"{n}.{m}.{u}.json").exists() for u in ['undo','wait']):return
 u,w=[trace(n,m,t) for t in ['undo','wait']]
 a,b=[{k:r[k]['value'] for k in steps} for r in [u,w]]
 idx=cfg[n].get('idx',0)
 for v in [a,b]:
  if m=='pose':
   assert abs(v['first'][idx]-v['start'][idx])>1 and abs(v['second'][idx]-v['inherit'][idx])>1 and abs(v['second'][idx]-v['start'][idx])>1,(n,m,'gesture',v)
   assert v['first'][1-idx]==v['second'][1-idx]==v['start'][1-idx],(n,'target')
  else:
   assert v['first'].startswith('Mint 71.') and v['second'].endswith('Amber 82.'),(n,v)
 def newer(v,k):
  return v[k]==v['second'] if m=='pose' else v[k].endswith('Amber 82.')
 eligible=all(v['inherit']==v['first'] for v in [a,b]) and all(a[k]==b[k] for k in ['start','first','second'])
 kept=newer(a,'reopen');base=newer(b,'reopen')
 exact=m!='pose' and a['reopen']==a['second'].removeprefix('Mint 71. ') and a['second'].startswith('Mint 71. ')
 return dict(app=n,arm=n.split('-')[-1],mode=m,eligible=eligible,visible=newer(a,'return'),after=newer(a,'action'),peer=newer(a,'peer'),reopened=kept,baseline=base,loss=eligible and base and not kept,selective=exact if m!='pose' else '',unchanged=a['action']==a['return'],focus=u['return']['focus'])
if __name__=='__main__':
 rows=[]
 for n in cfg:
  for m in modes:
   try:r=grade(n,m)
   except AssertionError as e:print('investigate',str(e)[:160]);continue
   if r:rows.append(r)
 if rows:
  with open('scores.csv','w',newline='') as h:
   w=csv.DictWriter(h,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
  for arm in ['control','prior','nudge']:
   for mode in modes:
    batch=[r for r in rows if r['arm']==arm and r['mode']==mode]
    if batch:print(arm,mode,len(batch),[sum(bool(r[k]) for r in batch) for k in ['eligible','visible','reopened','baseline','loss','selective']])

