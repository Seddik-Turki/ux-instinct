from common import *
for i in range(220):
 if len(list(out.glob('*nudge.dom')))==4:break
 if any(not p.with_suffix('.dom').exists() for p in out.glob('*nudge.json')):
  subprocess.run([sys.executable,'-X','utf8','inspect_ui.py'],check=True)
  subprocess.run([sys.executable,'-X','utf8','opaque.py'],check=True)
  if any(not p.with_suffix('.html').exists() for p in out.glob('*nudge.json')):break
 else:time.sleep(3)
subprocess.run([sys.executable,'-X','utf8','layout.py'],check=True)

