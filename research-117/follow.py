from study import *
import concurrent.futures,time
def execute(cmd):
 with (root/(cmd.replace(' ','-')+'.log')).open('w') as log:
  result=subprocess.run([sys.executable,'-X','utf8',*cmd.split()],stdout=log,stderr=subprocess.STDOUT,timeout=260)
 print(cmd,result.returncode,flush=True)
 return result.returncode
stop=time.monotonic()+920
todo={f"{k}-{m.split('-')[-1]}-nudge" for k,m,a in plan}
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
 jobs=[]
 while todo and time.monotonic()<stop:
  for stem in sorted(todo):
   p=out/(stem+'.json')
   if p.exists() and time.time()-p.stat().st_mtime>1:
    todo.remove(stem)
    if not read(p)['valid']:print('invalid',stem);continue
    jobs.append(pool.submit(execute,'measure_build.py '+stem))
  time.sleep(4)
 if len(jobs)==4:assert execute('compare.py')==0
 for job in jobs:assert job.result()==0
 if len(jobs)==4:
  tasks=[pool.submit(execute,cmd) for cmd in ['holds.py','live.py Review','live.py Revision','ballot_test.py','repeat.py','tabtest.py']]
  for job in tasks:assert job.result()==0

