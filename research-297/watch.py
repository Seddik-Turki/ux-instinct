from common import *
import subprocess
for i in range(180):
 ready=list(out.glob('show*-nudge.json'))
 if ready and all(read(p)['valid'] for p in ready):
  if any(not f.with_suffix('.768').exists() for f in ready):
   subprocess.run([sys.executable,'-X','utf8','scout.py'],check=True)
   print(len(ready),'available',flush=True)
  if len(ready)==4:break
 elif ready:break
 time.sleep(10)
