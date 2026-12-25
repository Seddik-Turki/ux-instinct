from pathlib import Path
import sys
sys.path.insert(0,str(Path('../research-117').resolve()))
from common import *
def samples(f):
 result={}
 for mode in ['escape','blur','commit','hold']:
  r=read(Path(f.stem+'.'+mode+'.json'))
  assert not r.get('issue') and not r['errors'] and sha(f.read_bytes())==r['source']
  if mode=='blur':assert True in r['blur']
  result[mode]=[[format(v,'.2f') for v in r[k][1]] for k in ['start','first','undo','preview','release','redo','back','again']]
 return result

