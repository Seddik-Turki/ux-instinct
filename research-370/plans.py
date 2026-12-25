from study import *
import time
seen=set()
end=time.monotonic()+2400
while len(seen)<4 and time.monotonic()<end:
 for f in out.glob('*-nudge.768'):
  if f.stem in seen:continue
  seen.add(f.stem)
  if not f.with_suffix('.scout').exists():
   s=subprocess.run([sys.executable,'-X','utf8','rotate.py','scout',f.stem],capture_output=True,encoding='utf8',timeout=100)
   print(f.stem,s.stdout[-100:],s.stderr[-100:],flush=True)
 time.sleep(4)
