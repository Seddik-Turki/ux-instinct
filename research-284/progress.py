from pathlib import Path
import time,subprocess,sys,json
folder=Path('outputs')
for _ in range(190):
 ready=sorted(folder.glob('show*.json'))
 if ready:
  assert all(json.loads(f.read_text())['valid'] for f in ready)
  if any(not f.with_suffix('.768').exists() for f in ready):
   for s in ['scout.py','legibility.py','bench.py']:
    subprocess.run([sys.executable,'-X','utf8',s],check=True)
   print(len(ready),'available',flush=True)
  if len(ready)==8:break
 time.sleep(10)
