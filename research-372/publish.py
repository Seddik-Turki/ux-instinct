from pathlib import Path
import subprocess,sys,time
for _ in range(100):
 if len(list(Path('.').glob('show*.json')))==8:break
 time.sleep(3)
else:raise TimeoutError()
for script in ['audit.py','split_gallery.py']:
 subprocess.run([sys.executable,'-X','utf8',script],check=True)


