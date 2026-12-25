from metrics import *
import evidence
targets=[(n,compare(n)) for n in cfg if compare(n)['addedJump']]
assert len(targets)==5
evidence.base=base.parent/'repeat'
evidence.base.mkdir(exist_ok=True)
rows=[]
with browser() as b:
 for n,d in targets:
  for m in methods:
   if not (evidence.base/(n+'.'+m+'.json')).exists():collect(b,n,m)
  row=compare(n);rows.append(row)
  print(n,d['wheel'],row['wheel'],row['addedJump'])
(evidence.base/'repeat.json').write_text(json.dumps(rows,indent=2))
