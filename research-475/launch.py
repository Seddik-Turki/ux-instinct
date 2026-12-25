import sys,subprocess,json,time
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from threading import Event
stop=Event()
def lane(model,repeat):
 dirs=[475]
 order={('astra',1):'ncp',('astra',2):'pnc',('sol',1):'cnp',('sol',2):'npc'}[model,repeat]
 for code in order:
  a=dict(c='control',p='prior',n='nudge')[code]
  for n in dirs:
   if stop.is_set():return
   d=Path('../research-'+str(n)).resolve()
   stem=f'show{repeat}-{model}-{a}'
   f=d/'outputs'/(stem+'.json')
   if f.exists():raise RuntimeError(stem)
   print(time.strftime('%H:%M:%S'),n,stem,'start',flush=True)
   cp=subprocess.run([sys.executable,'-u','-X','utf8','study.py',model,'show'+str(repeat),a],cwd=d,capture_output=True,encoding='utf8',errors='replace')
   if not f.exists():
    stop.set()
    print(n,stem,'no result',cp.returncode,cp.stderr[-110:],flush=True)
    return
   meta=json.loads(f.read_text())
   if not meta['valid']:stop.set()
   print(n,stem,meta['valid'],meta.get('errors'),flush=True)
with ThreadPoolExecutor(4) as pool:
 jobs=[pool.submit(lane,m,r) for m in ['astra','sol'] for r in [1,2]]
 for j in jobs:j.result()












