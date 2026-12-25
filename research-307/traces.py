from common import *
import base64
fields={'reload':['start','saved','first','preview','returned'],'reopen':['start','move3','away','return','reopen'],'interrupt':['start','move0','move1','move2','move3','away','return','tap','undoTap','undoHold','redoHold','redoTap'],'hold':['start','move0','move1','move2','move3','tap','undoTap','undoHold','redoHold','redoTap'],'row':['before','picked','after','undo','redo']}
views=['Front','Right','Back','Left']
def probe(f):
 r={}
 for k,steps in fields.items():
  d=read(f.with_suffix('.'+k))
  assert d['source']==matches(f)['output'] and not d.get('issue') and not d['errors'],(f,k)
  r[k]=None if d.get('missing') else [d[x] for x in steps]
 r['images']={'reload'+k:base64.b64encode(f.with_suffix('.'+k+'.jpg').read_bytes()).decode() for k in fields['reload']}
 for v in views:
  label=f.stem+'.'+v
  d=read(root/'camera'/(label+'.json'))
  assert not d.get('issue') and not d['errors'] and d['source']==matches(f)['output'],(f,v,d.get('issue'))
  r[v]=[d['initial'],d['final']]
  for pos in ['before','after']:
   r['images'][v+pos]=base64.b64encode((root/'camera'/(label+'.'+pos+'.jpg')).read_bytes()).decode()
 return r
