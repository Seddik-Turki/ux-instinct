from harness import *
import subprocess,time
def invoke(name):
 with (root/(name+'-watch.log')).open('a',encoding='utf8') as fd:
  status=subprocess.run([sys.executable,'-X','utf8',name+'.py'],cwd=root,stdout=fd,stderr=subprocess.STDOUT,timeout=480)
  if status.returncode:print('Inspect',name,flush=True)
for n,m,a in plan:
 f=out/f"{n}-{m.split('-')[-1]}-{a}.html"
 limit=time.monotonic()+480
 while not f.with_suffix('.json').exists():
  if time.monotonic()>limit:sys.exit(24)
  time.sleep(5)
 if not f.exists():
  print('No HTML',f.stem,flush=True)
  continue
 matches(f)
 build()
 if not f.with_suffix('.results').exists():invoke('editor' if n=='proof' else 'spatial')
 print('Checked',f.stem,flush=True)

