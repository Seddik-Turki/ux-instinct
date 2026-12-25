from evidence import *
rows=[]
for n in cfg:
 for m in modes:
  r=inspect_case(n,m)[1]
  assert r['up'] and r['click'] and not r['early_new'] and not r['press_sent']
  if m=='change' and needs(n):assert dict(r,run=2)==inspect_case(n,m,2)[1]
  rows.append(r)
for arm in ['control','prior','nudge']:
 for m in modes:
  g=[r for r in rows if r['arm']==arm and r['mode']==m]
  print(arm,m,{k:sum(r[k] for r in g) for k in ['before_new','sent','unintended','stored_sent','stored_new','draft','errors']})
(lab/'scores.json').write_text(json.dumps(rows,indent=2))
