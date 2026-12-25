import subprocess,time,sys,json
from pathlib import Path
seen=set()
for _ in range(1200):
 src=Path('selectors.json')
 items=[p.stem for p in Path('outputs').glob('*.390')]
 for name in items:
  if name in seen:continue
  subprocess.run([sys.executable,'-X','utf8','direct.py',name],check=True)
  seen.add(name)
 if len(seen)==8:break
 time.sleep(4)
