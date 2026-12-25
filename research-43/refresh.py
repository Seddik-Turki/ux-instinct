"""Publish only pairs with both applications tested. Leave the earlier report on disk until a pair is complete."""
from review import *
import time,subprocess,sys,csv
def completed():
 pairs=[]
 for spec in read(root/'plan.json'):
  app,model,arm,*rep=spec.split()
  if arm!='skill':continue
  base=app+'-'+model.split('-')[-1]+'-r'+rep[0]
  if all((root/(base+'-'+name+'-actions.json')).exists() for name in ['control','skill']):pairs.append(base)
 return pairs
def redraw():
 proc=subprocess.run([sys.executable,'-X','utf8','report.py'],cwd=root,capture_output=True,encoding='utf8')
 if proc.returncode:raise RuntimeError(proc.stderr[-420:])
 with (root/'outcomes.csv').open(encoding='utf8') as f:rows=list(csv.DictReader(f))
 for r in rows:
  if '?' in r.values():print('Inspect',r['pair'],r['task'],flush=True)
 print(len(set(r['pair'] for r in rows)),'reported',flush=True)
if __name__=='__main__':
 previous=[]
 deadline=time.monotonic()+620
 while True:
  ready=completed()
  if ready!=previous:
   redraw()
   previous=ready
   deadline=time.monotonic()+620
  if len(previous)==12:break
  if time.monotonic()>deadline:sys.exit(24)
  time.sleep(15)
