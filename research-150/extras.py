from study import *
import time
for _ in range(240):
 if len(read(root/'selectors.json'))==12:break
 time.sleep(4)
assert len(read(root/'selectors.json'))==12
for script in ['../research-151/rapid.py nudge','small.py','adaptercheck.py','startup.py']:
 tokens=script.split()
 cwd=Path(tokens[0]).parent
 subprocess.run([sys.executable,'-X','utf8',Path(tokens[0]).name,*tokens[1:]],check=True,cwd=cwd)
 if 'rapid' in script:
  for f in cwd.glob('show*.json'):
   shutil.copyfile(f,out/(f.stem+'.rapid'))
