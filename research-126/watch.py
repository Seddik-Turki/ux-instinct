from study import *
import time
stop=time.monotonic()+1850
seen=set()
while time.monotonic()<stop and len(seen)<8:
 done=set(out.glob('*.json'))
 if done-seen:
  time.sleep(2)
  subprocess.run([sys.executable,'-X','utf8','inspect_ui.py'],check=True)
  seen|=done
  if any(not read(f)['valid'] for f in done):break
 time.sleep(5)



