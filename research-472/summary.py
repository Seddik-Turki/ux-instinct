from repeat import *
for arm in ['control','prior','nudge']:
 for m in scenarios:
  rows=[inspect_case(out/(n+'.html'),m)[1] for n in cfg if n.endswith(arm)]
  assert len(rows)==4
  print(arm,m,{k:sum(row[k] for row in rows) for k in ['matched',*keys]})
for n in cfg:
 if differences(n):
  print(n,differences(n))
  for mode in scenarios:
   a,b=[inspect_case(out/(n+'.html'),mode,i)[1] for i in [1,2]]
   assert dict(a,run=2)==b
   x,y=[read(folder/f'{n}.{mode}.{i}.json') for i in [1,2]]
   assert all(x[k]['angles']==y[k]['angles'] for k in stages)
