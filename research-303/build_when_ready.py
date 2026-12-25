from pathlib import Path
import subprocess,time,sys
for _ in range(120):
 if len(list(Path('outputs').glob('*.repeat')))==8:break
 time.sleep(2)
else:raise TimeoutError()
for arg in ['audit.py','results.py','compare.py']:
 subprocess.run([sys.executable,'-X','utf8',arg],check=True)
