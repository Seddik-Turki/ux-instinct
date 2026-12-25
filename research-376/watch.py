from pathlib import Path
import subprocess,sys,time,json
from concurrent.futures import ThreadPoolExecutor
def watch(d):
 end=time.monotonic()+3800
 seen=set()
 while len(seen)<4 and time.monotonic()<end:
  for f in (d/'outputs').glob('*-nudge.json'):
   if f in seen:continue
   try:meta=json.loads(f.read_text())
   except ValueError:continue
   seen.add(f)
   if not meta.get('valid'):print(f.name,'invalid',flush=True);return
   for k in ['inspect_apps.py','scout.py']:
    z=subprocess.run([sys.executable,'-X','utf8',k,f.stem],cwd=d,capture_output=True,encoding='utf8',errors='replace',timeout=150)
    with (d/'observe.log').open('a',encoding='utf8') as log:log.write(f.stem+' '+k+' '+str(z.returncode)+'\n'+z.stderr[-430:]+'\n')
    if z.returncode:break
   print(d.name,f.stem,k,z.returncode,flush=True)
  time.sleep(4)
with ThreadPoolExecutor(2) as pool:
 list(pool.map(watch,[Path('../research-'+str(i)).resolve() for i in [376]]))

