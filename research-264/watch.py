from study import *
import time
end=time.monotonic()+2400
while time.monotonic()<end:
 done=list(out.glob('show*.json'))
 if any(not f.with_suffix('.1280').exists() and read(f)['valid'] for f in done):
  subprocess.run([sys.executable,'scout.py'],check=True)
  subprocess.run([sys.executable,'layout.py'],check=True)
 if len(done)==8:break
 time.sleep(6)
