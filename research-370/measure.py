from pathlib import Path
import sys,time,json,subprocess,threading
from concurrent.futures import ThreadPoolExecutor
guard=threading.Lock()
jobs=[]
seen=set()
def run(d,n,group):
 for args in group:
  s=subprocess.run([sys.executable,'-X','utf8',*args.split(),n],cwd=d,capture_output=True,encoding='utf8',errors='replace',timeout=280)
  with guard:
   with (d/('tests-'+n+'.log')).open('a',encoding='utf8') as log:log.write(args+' '+str(s.returncode)+'\n'+s.stdout+s.stderr)
   if s.returncode:print(n,args,'failed',s.stderr[-140:],flush=True)
 print(d.name,n,group[0],'done',flush=True)
with ThreadPoolExecutor(3) as pool:
 end=time.monotonic()+4100
 while len(seen)<4 and time.monotonic()<end:
  for k in [370]:
   d=Path('../research-'+str(k)).resolve()
   try:cfg=json.loads((d/'selectors.json').read_text())
   except ValueError:continue
   for n,c in cfg.items():
    if not n.endswith("-nudge"):continue
    if c.get('fatal') and (d/'outputs'/(n+'.startup')).exists():
     seen.add((k,n))
     continue
    if (k,n) in seen or not ('chat' in c and 'note' in c):continue
    if k==370 and not (c.get('broken') or c.get('grip')):continue
    seen.add((k,n))
    groups=[['send_paths.py','text_test.py','abrupt.py','boundaries.py']]
    if k==370 and not c.get('broken'):groups.insert(0,['rotate.py turn,cancel,resize','arrows.py','oblique.py'])
    if k==355:groups.insert(0,['stories.py'])
    for group in groups:jobs.append(pool.submit(run,d,n,group))
    print('Testing',k,n,flush=True)
  time.sleep(4)
for job in jobs:job.result()
