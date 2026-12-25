from pathlib import Path
import sys
sys.path.insert(0,str(Path('../research-117').resolve()))
from common import *
def samples(f):
 result={}
 for mode in ['tap','hold']:
  r=read(Path(f.stem+'.'+mode+'.json'))
  assert not r.get('issue') and not r['errors'] and sha(f.read_bytes())==r['source']
  def state(k):
   pos,title=r[k]
   status='Closed' if title is None else 'Original' if title==r['start'][1] else 'Edited' if title==r['typed'][1] else 'Other'
   return [status,', '.join(format(x,'.2f') for x in pos[1])]
  result[mode]=[state(k) for k in ['start','typed','move','return','textUndo','sceneUndo','textRedo','final']]
 return result
