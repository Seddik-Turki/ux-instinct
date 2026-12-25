from pathlib import Path
import sys
base=Path(__file__).resolve().parent
sys.path.insert(0,str(base.parent/'research-492'))
import trial
from trial import *
sys.path.insert(0,str(base.parent/'research-490'))
from derive import key,origin,patch,version
def records(name):
 return lab/'held' if name=='original' else base/'guard-runs'
if __name__=='__main__':
 f=version('guard')
 assert matches(f)['parent']==matches(origin)['output']
 assert f.read_bytes()==patch(get(origin)).encode()
 trial.folder=records('guard');trial.folder.mkdir(exist_ok=True)
 trial.source=lambda k:f
 with browser() as b:
  for i in [1,2]:
   for m in modes:trial.run_case(b,key,m,i)
