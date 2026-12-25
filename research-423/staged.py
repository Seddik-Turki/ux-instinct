from study import *
from concurrent.futures import ThreadPoolExecutor
import time
with (root/'freeze.json').open('x') as h:h.write(json.dumps(sign(),indent=2))
def run(k,m,a):
 old=root.parent/'research-419/outputs'
 start=time.monotonic()
 while time.monotonic()-start<850:
  files=[old/f"{k}-{m.split('-')[-1]}-{arm}.json" for arm in ['control','nudge']]
  if all(f.exists() for f in files):
   time.sleep(1)
   if not all(read(f)['valid'] for f in files):return
   return generate(k,m,a)
  time.sleep(10)
 print('No completed pair',k,m)
with ThreadPoolExecutor(4) as pool:
 jobs=[pool.submit(run,*args) for args in plan]
 for j in jobs:j.result()
