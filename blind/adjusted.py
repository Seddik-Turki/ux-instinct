import csv,json
from pathlib import Path as P
from collections import defaultdict
rows=list(csv.DictReader(P('builds.csv').open(encoding='utf-8-sig')))
changes=defaultdict(lambda:defaultdict(list))
data=[['id','app','model','host','arm','rep','probe','pass']]
for r in rows:
 x=json.loads(P('corrected' if r['app']=='player' else 'stress',r['id']+'.json').read_text())
 assert x['sha']==r['code'] and len(x['checks'])==2
 if x['errors']:print(r['id'],x['errors'][:1])
 for k,v in x['checks'].items():
  changes[k][r['arm']].append(v)
  data.append([*[r[y] for y in data[0][:6]],k,int(v)])
with P('exploratory.csv').open('w',newline='',encoding='utf-8-sig') as f:csv.writer(f).writerows(data)
lines=['# Exploratory probes after unmasking','','These follow-ups were chosen after both arms hit the ceiling. They reuse the 96 original scripts and follow the same browser setup. Each probe has 12 builds per arm across the two models, two reference excerpts and three generations. Some outcomes depend on the previous action. Keep these descriptive results separate from the locked study.','','| Additional probe | Alone | With skill |','|---|---:|---:|']
for k,v in changes.items():
 a,b=sum(v['alone']),sum(v['skill'])
 lines.append(f'| {k} | {a}/12 | {b}/12 |')
print('\n'.join(lines))
P('EXPLORATORY.md').write_text('\n'.join(lines)+'\n',encoding='utf8')


