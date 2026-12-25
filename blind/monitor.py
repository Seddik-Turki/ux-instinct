import score,time,re,json,hashlib,sys
from pathlib import Path as P
from concurrent.futures import ThreadPoolExecutor
def scan(uid):
 code=P('runs',uid+'.js').read_bytes()
 assert hashlib.sha256(code).hexdigest()==json.loads(P('runs',uid+'.json').read_text())['sha']
 return not re.search(rb'\b(?:fetch|eval|XMLHttpRequest|WebSocket|import|sendBeacon)\s*\(|https?://(?!www.w3.org/2000/svg)',code)
for stage in ['results','replay']:
 score.out=P(stage);score.out.mkdir(exist_ok=True)
 seen=set()
 while True:
  ready=[p.stem for p in sorted(P('runs').glob('*.json')) if p.stem not in seen and not (score.out/p.name).exists()]
  if len(ready)>=6 or len(list(P('runs').glob('*.json')))==96:
   if not ready:break
   ids=[u for u in ready if scan(u)]
   if len(ids)<len(ready):print('Review',set(ready)-set(ids),flush=True)
   with ThreadPoolExecutor(3) as pool:list(pool.map(score.batch,[ids[i::3] for i in range(3)]))
   seen.update(ready)
   print(stage,len(list(score.out.glob('*[0-9].json'))),flush=True)
  else:time.sleep(5)

