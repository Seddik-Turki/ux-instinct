import publish as p
import json
rows=[]
for name in ['original','guard']:
 assert len(p.samples(name))==40
 for m in p.modes:
  for i in [1,2]:
   row=p.evidence.inspect_case(p.key,m,i)[1]
   print(name,m,i,*(row[k] for k in ['remote','seen','released','stored','blocked','fresh','complete']))
   assert row['complete']==(name=='guard' or m=='idle')
   if m=='change':
    assert row['remote'] and row['seen']
    assert row['released']==row['stored']==int(name=='original')
   rows.append(dict(version=name,**row))
p.Path('results.json').write_text(json.dumps(rows,indent=2))
