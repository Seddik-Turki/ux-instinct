from study import *
old=root.parent/'research-200'
import time
for k,m,a in plan:
 if sys.argv[1]!=k or not m.endswith(sys.argv[2]):continue
 deadline=time.monotonic()+1800
 while time.monotonic()<deadline:
  paths=[old/'outputs'/f"{k}-{m.split('-')[-1]}-{arm}.json" for arm in ['control','nudge']]
  if all(p.exists() for p in paths):
   time.sleep(1)
   for path in paths:
    d=read(path)
    assert d['valid'] and d['model']==m and sha(prompt(k).encode())==d['prompt']
   subprocess.run([sys.executable,'study.py',sys.argv[2],k],check=True)
   break
  time.sleep(8)
 else:raise TimeoutError
