from pathlib import Path
import subprocess,time,sys
for _ in range(150):
 ready=sorted(Path('outputs').glob('*.title'))
 if any(not f.with_suffix('.handoff').exists() or not (Path('../research-287')/(f.stem+'.Left.json')).exists() for f in ready):
  subprocess.run([sys.executable,'-X','utf8','handoff.py'],check=True)
  subprocess.run([sys.executable,'-X','utf8','camera.py'],cwd='../research-287',check=True)
  print(len(ready),'supplementary trials',flush=True)
 if len(ready)==8:break
 time.sleep(10)
