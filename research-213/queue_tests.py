from study import *
import time,concurrent.futures
def launch(pair):
 stem,seq=pair
 for script in seq:
  r=subprocess.run([sys.executable,'-X','utf8',script+'.py',stem],capture_output=True,text=True,encoding='utf8')
  if r.returncode:print(stem,script,r.stderr[-200:],flush=True)
  if script in ['views','orbit']:print(r.stdout.strip(),flush=True)
 print(stem,seq,'done',flush=True)
done=set()
with concurrent.futures.ThreadPoolExecutor(5) as pool:
 for i in range(460):
  for f in out.glob('show*.390'):
   if f.stem in done:continue
   done.add(f.stem)
   for seq in [['views','orbit'],['test'],['touch','two'],['ink']]:
    pool.submit(launch,(f.stem,seq))
  if len(done)==8:break
  time.sleep(4)
subprocess.run([sys.executable,'sweep.py'],check=True)
