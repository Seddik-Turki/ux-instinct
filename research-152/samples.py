from pathlib import Path
import sys
sys.path.insert(0,str(Path('../research-117').resolve()))
from common import *
def samples(f):
 result={}
 for mode in ['frame','key']:
  dest=Path('../research-146')/Path(f.stem+'.'+mode+'.json')
  r=read(dest)
  assert r['valid'] and not r.get('issue') and not r['errors'] and sha(f.read_bytes())==r['sha']
  def pair(k):
   return [format(i,'.2f') for i in r[k][1]] if k in r else ['—','—']
  result[mode]=[pair(k) for k in ['start','held','away','back','moved','released']]
 r=read(Path(f.stem+'.json'))
 assert r['valid'] and not r.get('issue') and not r['errors'] and sha(f.read_bytes())==r['sha']
 result['swap']=[[' / '.join(format(v,'.2f') for v in r[k][i]) for i in [1,0]] for k in ['start','held','released','fresh','undo1','undo2']]
 return result
