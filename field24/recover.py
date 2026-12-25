from trial import *
verify()
outstanding=[j for j in jobs() if not P('runs',j['id']+'.json').exists()]
def worker(j):
 uid=j['id'];path=P('runs',uid+'.json')
 for _ in range(90):
  if path.exists():return
  failures=[x for x in read('generation.log').splitlines() if uid in x and ('timeout' in x.lower() or 'timed out' in x.lower() or '[' in x)]
  if failures:
   print('Provider failure',uid,flush=True)
   if not run(j):print('retry failed',uid,flush=True)
   return
  time.sleep(5)
with cf.ThreadPoolExecutor(2) as pool:list(pool.map(worker,outstanding))
