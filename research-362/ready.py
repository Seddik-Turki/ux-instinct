from pathlib import Path
import time,subprocess,sys
for i in range(100):
 if len(list(Path('.').glob('show*.json')))==8:break
 time.sleep(3)
else:raise AssertionError('missing handoff')
subprocess.run([sys.executable,'-X','utf8','gallery.py'],check=True)
