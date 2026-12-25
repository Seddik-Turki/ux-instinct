from common import *
def samples(f):
 result={}
 for mode in ['switch','same']:
  r=read(f.with_suffix('.'+mode))
  assert not r.get('issue') and not r['errors'] and sha(f.read_bytes())==r['source']
  def state(k):
   return [', '.join(format(x,'.2f') for x in r[k][i]) for i in [1,0,2]]
  result[mode]=[state(k) for k in ['start','hold','selected','sofa','undo1','undo2','redo1','redo2']]
 r=read(f.with_suffix('.touch'))
 assert not r.get('issue') and not r['errors'] and sha(f.read_bytes())==r['source']
 result['touch']=[state(k) for k in ['start','preview','cancel','again','release','undo','redo','settled']]
 r=read(f.with_suffix('.two'))
 assert not r.get('issue') and not r['errors'] and sha(f.read_bytes())==r['source']
 result['two']=[state(k) for k in ['start','held','landing','other','owner','end','undo','redo']]
 r=read(f.with_suffix('.persist'))
 assert not r.get('issue') and not r['errors'] and sha(f.read_bytes())==r['source']
 result['persist']=[state(k) for k in ['start','move','undo','redo','preview','cancel','release','opened']]
 return result
