from jobs import *
import subprocess,time
last=0
start=time.monotonic()
while time.monotonic()-start<4*3600:
 paths=[f for n in (509,516) for f in (folder(n)/'outputs').glob('*.json')]
 if len(paths)>last and all(time.time()-p.stat().st_mtime>2 for p in paths):
  subprocess.run([sys.executable,'-u','-X','utf8','chatcheck.py'],check=True)
  last=len(paths)
  if last==24:break
 time.sleep(30)
