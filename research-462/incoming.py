from study import *
import time
seen=set()
for _ in range(260):
 found=[]
 for f in out.glob('*.json'):
  if f.stem in seen or not f.with_suffix('.html').exists():continue
  if time.time()-f.stat().st_mtime<1:continue
  seen.add(f.stem);found.append(f.stem)
 if found:
  subprocess.run([sys.executable,'-X','utf8','-u','survey.py',*found],check=True)
 if len(seen)==12:break
 time.sleep(6)
