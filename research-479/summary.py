from repeat import *
data=[]
for n in [*cfg,'repair']:
 for m in modes:
  row=inspect_case(n,m)[1]
  data.append(row)
  if needs(n):
   assert dict(row,run=2)==inspect_case(n,m,2)[1]
   a,b=[read(folder/f'{n}.{m}.{i}.json') for i in [1,2]]
   assert all(a[k]['text']==b[k]['text'] for k in stages if k in a)
for arm in ['control','prior','nudge','diagnostic']:
 for m in modes:
  group=[r for r in data if r['arm']==arm and r['mode']==m]
  print(arm,m,*[sum(bool(r[k]) for r in group) for k in ['shared','sent','cleared','focused','typed','empty','redo','once','reopen','full','errors']])
(lab/'scores.json').write_text(json.dumps(data,indent=2))
