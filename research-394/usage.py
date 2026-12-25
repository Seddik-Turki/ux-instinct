from study import *
import csv,statistics
rows=[]
for k,m,arm in plan:
 for r in ([392,394] if arm=='nudge' else [392]):
  f=root.parent/f'research-{r}'/'outputs'/f"{k}-{m.split('-')[-1]}-{arm}.json"
  a=read(f)
  assert a['prompt']==sha(prompt(k).encode()) and a['valid'] and a['output']==sha(f.with_suffix('.html').read_bytes())
  if arm=='control':assert a==read(out/f.name)
  rows.append(dict(group='control' if arm=='control' else str(r),app=k,model=m,chars=len(a['hint']),**a['usage'][-1]))
with open('usage.csv','w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
for group in ['control','392','394']:
 vals=[v for v in rows if v['group']==group]
 print(group,len(vals),{k:statistics.mean(v[k] for v in vals) for k in ['chars','input_tokens','output_tokens']})

