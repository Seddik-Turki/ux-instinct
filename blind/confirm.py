import stress,score,json,csv
from pathlib import Path
rows=list(csv.DictReader(Path('builds.csv').open(encoding='utf-8-sig')))
miss={r['id'] for r in csv.DictReader(Path('exploratory.csv').open(encoding='utf-8-sig')) if r['pass']=='0'}
def pair(r):return tuple(r[f] for f in ['model','host','rep','app'])
want={pair(r) for r in rows if r['id'] in miss}
out={}
with score.sync_playwright() as pw:
 b=pw.chromium.launch(channel='chrome')
 for r in rows:
  if pair(r) not in want:continue
  uid=r['id']
  out[uid]=[stress.single(b,uid)['checks'] for _ in range(2)]
  print(uid,r['arm'],pair(r),[list(x.values()) for x in out[uid]],flush=True)
 b.close()
Path('confirm.json').write_text(json.dumps(out,indent=2))
