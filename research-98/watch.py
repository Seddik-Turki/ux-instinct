from common import *
import revised
stems=[out/f"{k}-{m.split('-')[-1]}-{a}" for k,m,a in plan+revised.plan]
start=time.monotonic()
while time.monotonic()-start<1050:
 ready=[s for s in stems if s.with_suffix('.json').exists() and s.with_suffix('.html').exists()]
 if any(not s.with_suffix('.390').exists() for s in ready):
  subprocess.run([sys.executable,'-X','utf8','scout.py'],check=True)
 if len(ready)==len(stems):break
 time.sleep(4)
