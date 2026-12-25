from study import *
import time
end=time.monotonic()+1300
seen=set()
while len(seen)<8 and time.monotonic()<end:
 done=set(out.glob('show*.json'))
 if done-seen:
  time.sleep(2)
  subprocess.run([sys.executable,'-X','utf8','inspect_ui.py'],check=True)
  seen|=done
  if not all(read(f)['valid'] for f in done):break
 time.sleep(4)
if len(list(out.glob('*.dom')))==8:
 for cmd in ['compare.py','ballot_test.py']:
  subprocess.run([sys.executable,'-X','utf8',cmd],check=True)

