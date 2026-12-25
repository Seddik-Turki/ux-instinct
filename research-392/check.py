from workflow import *
from geometry import *
def readv(f,k):
 d=read(f.with_suffix('.'+k))
 assert d['source']==matches(f)['output'] and not d['errors'] and not d.get('issue'),(f,k,d.get('issue'),d.get('errors'))
 return d
def angles(f,v):
 c=cfg[f.stem]
 if c.get('read')=='labels':
  a=[re.search(label+r'\s*([+\-\u2212]?\d+)\s*\u00b0',v['text'],re.I).group(1) for label in ['Cobalt','Coral','Mint']]
 elif c.get('read')=='panel':a=v['panel']
 elif c.get('read')=='degrees':a=v['degrees']
 else:
  a=[x[2] for x in v['inputs'] if x[1]==c.get('read','range')]
  if len(a)!=3:a=v['degrees']
 assert len(a)>=3,(f,a)
 return [float(a[j].replace(',','.').replace('\u2212','-').replace('\u00b0','').strip()) for j in c.get('order',[0,1,2])]
def delta(a,b):return abs(signed(a-b))
def equal(a,b):return all(delta(x,y)<.55 for x,y in zip(a,b))
def describe(f):
 if cfg[f.stem].get('fatal'):
  v=read(f.with_suffix('.startup'))
  assert v['source']==matches(f)['output'] and v['blocked'] and v['errors']==[cfg[f.stem]['fatal']]
  return dict.fromkeys(['turn.top', 'turn.grab', 'turn.turn', 'turn.drop', 'turn.undo', 'turn.redo', 'cancel.escape', 'cancel.drop', 'resize.turn', 'resize.resize', 'resize.tiny', 'resize.drop', 'arrow.picked', 'arrow.once', 'arrow.held', 'arrow.undo', 'arrow.redo', 'oblique.orbit', 'oblique.away', 'oblique.back', 'oblique.drop', 'written', 'back', 'forward', 'sent', 'close-note', 'close-chat'],'The app stopped during startup. This is the original screen. This step could not run.')
 d=readv(f,'test')
 out={}
 for mode,steps in [('turn', ['top', 'grab', 'turn', 'drop', 'undo', 'redo']), ('cancel', ['escape', 'drop']), ('resize', ['turn', 'resize', 'tiny', 'drop']), ('arrow', ['picked', 'once', 'held', 'undo', 'redo']), ('oblique', ['orbit', 'away', 'back', 'drop'])]:
  if 'broken' in cfg[f.stem]:
   for k in steps:out[mode+'.'+k]='Viewer unavailable. Showing the original startup screen.'
   continue
  data=readv(f,mode)
  for k in steps:
   v=data[k];a=angles(f,v)
   out[mode+'.'+k]=('Front elevation did not open. Perspective view. ' if cfg[f.stem].get('noPlan') and mode!='oblique' else '')+'Cobalt, coral, mint · '+' / '.join(f'{x:g}°' for x in a)
 for k,tag in [('written','full'),('back','back'),('forward','forward')]:
  a,b=d['observed'] if tag=='full' and 'observed' in d else d[tag]
  out[k]='Label edit '+('present' if a==d['full'][0] else 'absent' if a==d['initial'][0] else 'changed')+'. Draft '+('present' if b==d['full'][1] else 'absent' if b==d['initial'][1] else 'changed')+'.'
 out['sent']=('After sending and undoing, ' if d['once'] else 'Send did not post once. After Undo, ')+('the composer is empty.' if d['retired'] else 'the composer contains text.')

 for k in ['close-note','close-chat']:
  v=readv(f,k)
  out[k]='After immediate close, '+('final edit restored.' if v['exact'] else 'earlier text restored.' if v['stale'] else 'initial text restored.' if v['missing'] else 'content changed.')
 return out
