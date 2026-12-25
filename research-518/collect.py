"""Local capture watcher. Never requests model calls."""
from jobs import *
import time,subprocess
start=time.monotonic()
last=-1
while time.monotonic()-start<4*3600:
 files=[f for n in names for f in (folder(n)/'outputs').glob('*.json')]
 if len(files)!=last and all(time.time()-f.stat().st_mtime>1 for f in files):
  rows=list(jobs())
  print(time.strftime('%H:%M:%S'),len(rows),'finished',sum(r['valid'] for *_,r in rows),'valid',flush=True)
  if rows:subprocess.run([sys.executable,'-u','-X','utf8','capture.py'],check=True)
  last=len(rows)
  if last==36:break
 time.sleep(18)

