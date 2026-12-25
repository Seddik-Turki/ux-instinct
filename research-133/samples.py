from pathlib import Path
import sys
sys.path.insert(0,str(Path('../research-117').resolve()))
from common import *
def samples(f):
 result={}
 for mode in ['End','Cancel','touchEnd','touchCancel']:
  dest=Path(f.stem+'.'+mode+'.json')
  r=read(dest)
  assert r['valid'] and not r.get('issue') and not r['errors'] and sha(f.read_bytes())==r['sha']
  def pair(k):
   return [format(i,'.2f') for i in r[k][1]] if k in r else ['—','—']
  result[mode]=[pair(k) for k in ['start','held','otherMove','next','drop','undo','redo']]
 return result
