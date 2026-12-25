from pathlib import Path
import json,csv,statistics
rows=[]
for p in sorted(Path('outputs').glob('*.json')):
 x=json.loads(p.read_text())
 a=p.stem.split('-')[-1]
 u=x['usage'][0]
 rows.append(dict(app=p.stem,arm=a,model=x['model'],hint_characters=len(x['hint']),input_tokens=u['input_tokens'],cached=u['cached_input_tokens'],uncached=u['input_tokens']-u['cached_input_tokens'],output_tokens=u['output_tokens'],failed_commands=sum(t.get('status')=='failed' for t in x['traces'])))
assert len(rows)==12
with open('usage.csv','w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=rows[0])
 w.writeheader()
 w.writerows(rows)
for a in ('control','nudge','prior'):
 fields=['hint_characters','uncached','output_tokens','failed_commands']
 print(a,{k:statistics.median(r[k] for r in rows if r['arm']==a) for k in fields})
