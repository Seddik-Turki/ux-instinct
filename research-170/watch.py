from study import *
import time
for _ in range(720):
 files=list(out.glob('*.json'))
 if any(not f.with_suffix('.html').exists() for f in files):break
 if any(not f.with_suffix('.dom').exists() for f in files):
  subprocess.run([sys.executable,'-X','utf8','inspect_ui.py'],check=True)
 if len(list(out.glob('*nudge.json')))==4:break
 time.sleep(4)
for script in ['startup','layout','opaque','adaptercheck']:
 subprocess.run([sys.executable,'-X','utf8',script+'.py'],check=True)
