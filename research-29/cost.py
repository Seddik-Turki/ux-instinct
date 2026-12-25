from pathlib import Path
import json
root=Path(__file__).resolve().parent
rows=[]
for f in sorted((root/'pilot').glob('*.json')):
 m=json.loads(f.read_text())
 usage=m['usage'][0]
 rows.append(dict(trial=f.stem,model=m['model'],arm=m['arm'],seconds=m['seconds'],**usage))
totals={}
for arm in ['draft','control','skill']:
 a=[r for r in rows if r['arm']==arm]
 totals[arm]={k:sum(r[k] for r in a) for k in ['input_tokens','output_tokens','cached_input_tokens']}
 totals[arm]['calls']=len(a)
print(totals)
delta=[]
for r in rows:
 if r['arm']=='skill':
  control=next((x for x in rows if x['trial']==r['trial'].replace('-skill','-control')),None)
  if control:delta.append(r['input_tokens']-control['input_tokens'])
print('input differences',delta)
(root/'cost.json').write_text(json.dumps(dict(totals=totals,observed_input_differences=delta,records=rows),indent=2))

