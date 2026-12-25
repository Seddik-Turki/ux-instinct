from common import *
from concurrent.futures import ThreadPoolExecutor
import subprocess
jobs=[]
def run_group(n,group):
 for args in group:
  s=subprocess.run([sys.executable,'-X','utf8',*args.split(),n],capture_output=True,encoding='utf8',errors='replace',timeout=240)
  with open('tests-'+n+'.log','a',encoding='utf8') as log:log.write(args+' '+str(s.returncode)+'\n'+s.stdout+s.stderr)
  if s.returncode:print(n,args,'failed',s.stderr[-150:],flush=True)
 print(n,group[0],'group done',flush=True)
seen=set()
with ThreadPoolExecutor(3) as pool:
 end=time.monotonic()+1250
 while len(seen)<4 and time.monotonic()<end:
  try:cfg=read(root/'selectors.json')
  except (ValueError,OSError):time.sleep(1);continue
  for n,c in cfg.items():
   if not n.endswith('nudge') or n in seen:continue
   seen.add(n)
   groups=[['send_paths.py','text_test.py','boundaries.py','remote.py','abrupt.py']]
   if not c.get('broken'):groups.insert(0,['rotate.py turn,cancel,resize','oblique.py','arrows.py','interrupt.py','seam.py','short.py'])
   for group in groups:jobs.append(pool.submit(run_group,n,group))
   print('Testing',n,flush=True)
  time.sleep(3)
for j in jobs:j.result()
print('Completed',len(seen))
