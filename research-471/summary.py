from evidence import *
data=[]
for n in cfg:
 f=out/(n+'.html')
 for m in scenarios:
  i=use_run(f,m)
  r=inspect_case(f,m,i)[1]
  assert r['selected']
  if i==2:
   a,b=[read(folder/f'{n}.{m}.{j}.json') for j in (1,2)]
   assert all(a[k]['text']==b[k]['text'] for k in stages)
   assert a['errors']==b['errors']
  data.append(r)
for arm in ('control','prior','nudge'):
 for m in scenarios:
  rows=[r for r in data if r['arm']==arm and r['mode']==m]
  assert len(rows)==4
  print(arm,m,{k:sum(bool(r[k]) for r in rows) for k in list(rows[0])[4:]},sum(all(r[k] for k in ('resume','typed','undo','redo','plan','draft')) for r in rows))
for n in cfg:
 r,s=[v for v in data if v['app']==n]
 diffs=[k for k in ['selected','resume','typed','undo','redo','plan'] if r[k]!=s[k]]
 if diffs:print(n,diffs)
(lab/'scores.json').write_text(json.dumps(data,indent=2))
