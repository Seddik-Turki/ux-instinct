import time,sys,subprocess
from pathlib import Path
for _ in range(120):
 if len(list(Path('outputs').glob('*.row')))==8:break
 time.sleep(2)
else:raise TimeoutError
for k in ['baseline','scores','compare']:
 subprocess.run([sys.executable,'-X','utf8',k+'.py'],check=True)
