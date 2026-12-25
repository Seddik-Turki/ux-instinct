from study import *
import time
for _ in range(520):
 files=list(out.glob('*.json'))
 if any(not f.with_suffix('.html').exists() for f in files):break
 if any(not f.with_suffix('.dom').exists() for f in files):
  for script in ['inspect_ui.py','opaque.py']:
   subprocess.run([sys.executable,'-X','utf8',script],check=True)
 if len(files)==12:break
 time.sleep(3)
subprocess.run([sys.executable,'-X','utf8','layout.py'],check=True)
