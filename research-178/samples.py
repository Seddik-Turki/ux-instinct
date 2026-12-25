from pathlib import Path
import sys
sys.path.insert(0,str(Path('../research-117').resolve()))
from common import *
def samples(f):
 result={}
 for mode in ['switch','same']:
  r=read(Path(f.stem+'.'+mode+'.json'))
  assert not r.get('issue') and not r['errors'] and sha(f.read_bytes())==r['source']
  def state(k):
   return [', '.join(format(x,'.2f') for x in r[k][i]) for i in [1,0,2]]
  result[mode]=[state(k) for k in ['start','hold','selected','sofa','undo1','undo2','redo1','redo2']]
 return result
