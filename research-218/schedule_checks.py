from pathlib import Path
import sys,subprocess,concurrent.futures,json,time
def run(t):
 name,script=t
 r=subprocess.run([sys.executable,'-X','utf8',script+'.py',name],capture_output=True,encoding='utf8')
 print(name,script,(r.stderr or r.stdout)[-160:] if r.returncode or 'Error(' in r.stdout else 'done',flush=True)
seen=set()
with concurrent.futures.ThreadPoolExecutor(3) as pool:
 for i in range(1200):
  new=[f.stem for f in Path('outputs').glob('*.390') if f.stem not in seen]
  for s in 'selection scope views orbit test touch branch release ink moving_labels'.split():
   for n in new:pool.submit(run,(n,s))
  seen.update(new)
  if len(seen)==8:break
  time.sleep(3)
