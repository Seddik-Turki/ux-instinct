import subprocess,time,sys,json
from pathlib import Path
seen=set()
for _ in range(1200):
 src=Path('selectors.json')
 items=json.loads(src.read_text()) if src.exists() else []
 for name in items:
  if name in seen:continue
  subprocess.run([sys.executable,'-X','utf8','intentional.py',name],check=True)
  seen.add(name)
 if len(seen)==8:break
 time.sleep(4)
