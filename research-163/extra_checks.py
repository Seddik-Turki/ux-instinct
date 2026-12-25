from study import *
import time
for i in range(270):
 try:cfg=read(root/'selectors.json')
 except ValueError:continue
 if len(cfg)==12:break
 time.sleep(4)
assert len(cfg)==12
for script in ['boundary','typecheck','small']:
 subprocess.run([sys.executable,'-X','utf8',script+'.py','nudge'],check=True)
