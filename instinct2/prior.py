from pathlib import Path as P
import csv,hashlib,json
before={x['id']:x for x in csv.DictReader(P('../instinct/builds.csv').open(encoding='utf-8-sig'))}
v=list(csv.DictReader(P('prior-votes.csv').open(encoding='utf-8-sig')))
for r in v:
 for side in ['A','B']:
  row=before[r[side]]
  assert [row[k] for k in ['app','model','rep']]==[r['app'],r['model'],r['run']]
 assert before[r[r['vote']]]['arm']==r['winner']
 print(r['app'],r['winner'],before[r['A']]['score'],before[r['B']]['score'])
P('prior').mkdir(exist_ok=True)
for uid,r in before.items():
 if r['arm']=='skill':
  code=P('../instinct/runs',uid+'.html').read_bytes()
  assert hashlib.sha256(code).hexdigest()==r['sha']
  P('prior',uid+'.html').write_bytes(code)
P('prior/manifest.json').write_text(json.dumps([r for r in before.values() if r['arm']=='skill'],indent=2))
