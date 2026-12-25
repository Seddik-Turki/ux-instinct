from study import *
import time,concurrent.futures
pool=concurrent.futures.ThreadPoolExecutor(4)
runs={}
for _ in range(610):
 todo=[(k,m,a) for k,m,a in plan if not (out/f"{k}-{m.split('-')[-1]}-{a}.json").exists()]
 if not todo:break
 for k,m,a in todo:
  name=k+'-'+m.split('-')[-1]
  pair=[root.parent/'research-193/outputs'/(name+'-'+arm+'.json') for arm in ['control','nudge']]
  if all(f.exists() for f in pair) and name not in runs and not (out/(name+'-nudge.attempt')).exists():
   assert all(read(f)['valid'] and read(f)['prompt']==sha(prompt(k).encode()) for f in pair)
   runs[name]=pool.submit(subprocess.run,[sys.executable,'study.py',name.split('-')[1],k],stdout=(root/(name+'.log')).open('w'),stderr=subprocess.STDOUT)
   print('Started',name,flush=True)
 for name,run in runs.items():
  if run.done():run.result().check_returncode()
 time.sleep(4)
pool.shutdown()
