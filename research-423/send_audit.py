from sent import *
rows=[]
for base in [root.parent/'research-419',root]:
 for f in sorted((base/'outputs').glob('*.html')):
  path=record(f)
  if not path.exists():continue
  z=read(path)
  assert matches(f)['output']==z['source'] and not z['errors']
  key=base.name+'-'+f.stem
  if z.get('unavailable'):
   rows.append(dict(app=key,available=False));continue
  for k in steps:assert z[k]['sha']==sha(path.with_suffix('.'+k+'.jpg').read_bytes())
  vals=[z[k]['values'][2] for k in steps]
  assert vals[0]=='Send 54.' and 'Draft 67.' in vals[2]
  row=dict(app=key,available=True,once=all(z[k]['sent']==1 for k in steps[1:]),revived=any('Send 54.' in v for v in vals[3:]),recovered=vals[5:]==['Draft 67.']*2,isolated=all(z[k]['values'][:2]==z['before']['values'][:2] and z[k]['pose']==z['before']['pose'] for k in steps))
  row['pass']=row['once'] and row['recovered'] and row['isolated'] and vals[1:5]==['','Draft 67.','','']
  rows.append(row)
  print(key,vals,row['pass'])
if rows:
 with open('sent.csv','w',newline='') as h:
  w=csv.DictWriter(h,fieldnames=list(dict.fromkeys(k for r in rows for k in r)));w.writeheader();w.writerows(rows)
