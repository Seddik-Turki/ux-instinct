from common import *
def samples(f):
 result={}
 for mode in ['key','escape','blur']:
  r=read(Path(f.stem+'.'+mode))
  assert not r.get('issue') and not r['errors'] and sha(f.read_bytes())==r['source'],(f,mode,r.get('issue'))
  keys=['start','held','lost','tap','undo1','undo2','redo1','redo2'] if mode=='key' else ['start','held','undo','preview','cancel','release','redo','again']
  result[mode]=[[', '.join(format(x,'.2f') for x in r[k][i]) for i in [1,0,2]] for k in keys]
 return result
