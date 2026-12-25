from pathlib import Path
import sys,time,subprocess
out=Path('outputs')
seen=set()
for _ in range(450):
 ready={p.stem for p in out.glob('*-nudge.json')}
 if ready-seen:
  print(ready-seen,flush=True)
  for script in ['scout','component','bench']:
   subprocess.run([sys.executable,'-X','utf8',script+'.py'],check=True)
  seen=ready
 if len(ready)==4:break
 time.sleep(4)
