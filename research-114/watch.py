from study import *
import concurrent.futures,time
def measure(stem):
 with (root/(stem+'.log')).open('w') as log:
  return subprocess.run([sys.executable,'-X','utf8','measure_build.py',stem],stdout=log,stderr=subprocess.STDOUT,timeout=200).returncode
stop=time.monotonic()+1740
todo={f"{k}-{m.split('-')[-1]}-{a}" for k,m,a in plan}
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
 pending={}
 while todo and time.monotonic()<stop:
  for stem in sorted(todo):
   p=out/(stem+'.json')
   if p.exists() and time.time()-p.stat().st_mtime>1:
    todo.remove(stem)
    if not read(p)['valid']:print(stem,'invalid');continue
    pending[stem]=pool.submit(measure,stem)
  time.sleep(4)
 for stem,job in pending.items():print(stem,job.result(),flush=True)
if len(pending)==8:
 for args in ['tabtest.py','canvas_keys.py','compare.py','live.py','qa.py Review','ballot_test.py']:
  print(args,flush=True)
  subprocess.run([sys.executable,'-X','utf8',*args.split()],timeout=180,check=True)

