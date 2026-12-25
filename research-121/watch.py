from study import *
import time
stop=time.monotonic()+850
seen=set()
while time.monotonic()<stop and len(seen)<4:
 done=set(out.glob('*nudge.json'))
 if done-seen:
  time.sleep(2)
  subprocess.run([sys.executable,'-X','utf8','inspect_ui.py'],check=True)
  seen|=done
 time.sleep(5)

