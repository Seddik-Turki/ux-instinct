"""Observe locally. Never launch model calls from the observer."""
import subprocess,time,sys
from pathlib import Path
from review import root,out,read
def run(s,*args):
 p=subprocess.run([sys.executable,'-X','utf8',s+'.py',*args],capture_output=True,encoding='utf8',timeout=300)
 if p.returncode:print(s,p.stdout[-220:],p.stderr[-260:],flush=True);sys.exit(p.returncode)
 for line in p.stdout.splitlines():
  if 'inspect' in line or 'FAILED' in line or 'excluded' in line or 'Counter' in line:print(line,flush=True)
for call in read(root/'plan.json'):
 if ' skill ' not in call:continue
 app,m,arm,r=call.split()
 name=f"{app}-{m.split('-')[-1]}-r{r}-{arm}"
 end=time.monotonic()+510
 while not (out/(name+'.json')).exists():
  if time.monotonic()>end:sys.exit(24)
  time.sleep(6)
 run('batch',name)
 run('review')
 if all((out/(Path(a['file']).stem+'1280.png')).exists() for a in read(root/'audit.json') if a['verified']):run('report')
 if app=='margin' and not (root/(name+'-same-document.json')).exists():
  run('close_tabs')
  run('parallel_edits')
 print('checked',name,flush=True)
