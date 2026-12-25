from study import *
import time
from concurrent.futures import ThreadPoolExecutor
from threading import Event
stop=Event()
def run(m,j):
 deadline=time.monotonic()+2400
 prior=[root.parent/f'research-{n}'/'outputs'/f'show{j}-{m}-{arm}.json' for n in [355,356] for arm in ['nudge','control']]
 while time.monotonic()<deadline and not stop.is_set():
  try:
   flags=[read(f).get('valid') for f in prior if f.exists()]
   if not all(flags):stop.set();return
   if len(flags)==4:break
  except ValueError:pass
  time.sleep(5)
 else:return
 if stop.is_set():return
 print(time.strftime('%H:%M:%S'),m,j,'follow-up',flush=True)
 cp=subprocess.run([sys.executable,'-u','-X','utf8','study.py',m,'show'+str(j),'nudge'],cwd=root,capture_output=True,encoding='utf8',errors='replace')
 f=out/f'show{j}-{m}-nudge.json'
 if not f.exists():stop.set();print(m,j,'no result',cp.returncode,flush=True);return
 if not read(f)['valid']:stop.set();print(m,j,read(f).get('errors'),flush=True);return
 for args in ['inspect_apps.py','scout.py','rotate.py scout']:
  q=subprocess.run([sys.executable,'-X','utf8',*args.split(),f.stem],cwd=root,capture_output=True,encoding='utf8',errors='replace',timeout=170)
  print(m,j,args,q.returncode,q.stderr[-150:],flush=True)
  if q.returncode:break
with ThreadPoolExecutor(4) as pool:
 jobs=[pool.submit(run,m,j) for m in ['sol','astra'] for j in [1,2]]
 for job in jobs:job.result()
