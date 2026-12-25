from evidence import *
for arm in ['control','prior','nudge']:
 good=0
 for n in cfg:
  if not n.endswith(arm):continue
  a,b=[inspect_case(out/(n+'.html'),m)[1] for m in scenarios]
  assert all(all(r[k] for k in ['stable','edit','shared','moved','back','resume']) for r in [a,b])
  assert a['undo']==a['alone']==a['reopen']
  assert b['undo']==b['alone']==b['reopen']==0
  good+=a['undo']==-1
  print(n,a['undo'],b['undo'],a['render'])
 print(arm,good)
assert len(list(folder.glob('*.json')))==24
