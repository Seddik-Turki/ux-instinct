from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import subprocess,sys,time,json
def work(n,jobs):
 for cmd in jobs:
  task=[sys.executable,'-X','utf8',*cmd.split(),n]
  v=subprocess.run(task,capture_output=True,encoding='utf8',errors='replace',timeout=330)
  with Path(n+'-extra.log').open('a',encoding='utf8') as a:a.write(cmd+' '+str(v.returncode)+'\n'+v.stdout+v.stderr[-550:]+'\n')
  print(n,cmd,v.returncode,flush=True)
seen=set()
with ThreadPoolExecutor(3) as pool:
 handles=[]
 while len(seen)<8:
  try:cfg=json.loads(Path('selectors.json').read_text())
  except ValueError:time.sleep(1);continue
  for n,c in cfg.items():
   if n in seen:continue
   seen.add(n)
   handles.append(pool.submit(work,n,['restore.py 382','handoff.py 382']))
   if c.get('weights'):handles.append(pool.submit(work,n,['stops.py','weights.py']))
  time.sleep(3)
 for f in handles:f.result()
