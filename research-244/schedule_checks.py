from pathlib import Path
import sys,subprocess,concurrent.futures,json,time
def run(t):
 name,script=t
 r=subprocess.run([sys.executable,'-X','utf8',script+'.py',name],capture_output=True,encoding='utf8')
 if r.returncode or 'Error(' in r.stdout:print(name,script,r.stderr[-160:],r.stdout[-120:],flush=True)
 else:print(name,script,'done',flush=True)
seen=set()
with concurrent.futures.ThreadPoolExecutor(3) as pool:
 for i in range(1500):
  src=Path('selectors.json')
  if src.exists():
   data=json.loads(src.read_text(encoding='utf8'))
   new=[n for n in data if n not in seen]
   for s in 'trial handoff language intentional sent baseline transfer revisit repeat boundary departure twotabs interleave unfinished visual pending longline'.split():
    for n in new:pool.submit(run,(n,s))
   seen.update(new)
   if len(seen)==8:break
  time.sleep(3)
