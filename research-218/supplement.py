from study import *
import time
for t in range(1250):
 files=[p for p in out.glob('*.390') if p.with_suffix('.html').exists()]
 for f in files:
  for script,ext in [('lost','same'),('overlay','overlay')]:
   if (root/(f.stem+'.'+ext)).exists():continue
   r=subprocess.run([sys.executable,'-X','utf8',script+'.py',f.stem],capture_output=True,encoding='utf8')
   print((r.stderr if r.returncode else r.stdout)[-225:],flush=True)
   if r.returncode:raise RuntimeError(script)
 if len(files)==8:break
 time.sleep(4)
