from pathlib import Path
import subprocess,time,sys
for i in range(60):
 if len(list(Path('outputs').glob('*.repeat')))==8:break
 time.sleep(2)
else:raise TimeoutError()
for args in [['audit.py'],['compare.py'],['preflight.py','390'],['preflight.py','1280']]:
 subprocess.run([sys.executable,'-X','utf8']+args,check=True)

