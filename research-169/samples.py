from pathlib import Path
import sys
sys.path.insert(0,str(Path('../research-117').resolve()))
from common import *
def samples(f):
 result={}
 for mode in ['normal','return']:
  r=read(Path(f.stem+'.'+mode+'.json'))
  assert not r.get('issue') and not r['errors'] and sha(f.read_bytes())==r['source']
  if mode=='return':assert r['afterTap']
  result[mode]=[[format(v,'.2f') for v in r[k][1]] for k in ['start','held','resume','tap','undo','back','redo','again']]
 return result

