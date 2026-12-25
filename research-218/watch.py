from study import *
import time
for _ in range(600):
 files=list(out.glob('show*.json'))
 if any(not f.with_suffix('.html').exists() for f in files):break
 if any(not f.with_suffix('.390').exists() for f in files):
  subprocess.run([sys.executable,'-X','utf8','scout.py'],check=True)
 if len(files)==8:break
 time.sleep(4)
if len(files)==8 and all(f.with_suffix('.390').exists() for f in files):
 for task in ['costs.py','layout.py','sweep.py']:subprocess.run([sys.executable,'-X','utf8',task],check=True)
