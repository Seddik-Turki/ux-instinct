from branch import base,modes,steps
from views import *
import base64
from functools import lru_cache
@lru_cache(None)
def samples(f):
 r=read(f.with_suffix('.views'))
 assert not r.get('issue') and not r['errors'] and r['source']==matches(f)['output']
 result={}
 for mode in views:
  rows=[]
  for i,step in enumerate(r[mode]['steps']):
   d=delta(r[mode]['steps'][max(i-1,0)],step)
   direction='Unmeasured'
   if d:
    x,y=d
    direction=('Right' if x>0 else 'Left') if abs(x)>abs(y) else ('Down' if y>0 else 'Up')
    if max(abs(x),abs(y))<4:direction='Still'
   point=', '.join(format(z,'.2f') for z in step['v'][1])
   rows.append(['Start' if not i else direction,', '.join(map(str,d)) if d else '—',point])
  result[mode]=rows
 o=read(f.with_suffix('.orbit'))
 assert not o.get('issue') and not o['errors'] and o['source']==r['source']
 rows=[]
 prev='initial'
 for img,key in zip(['initial','rotated','right','back'],['start','after','moved','end']):
  d=delta(o[prev],o[img])
  label='Start' if img=='initial' else ('Orbit' if o['orbit'] else 'No orbit') if img=='rotated' else ('Right' if d[0]>0 else 'Left') if d and abs(d[0])>=4 else 'Unclear'
  rows.append([label,', '.join(map(str,d)) if d else '—',', '.join(format(z,'.2f') for z in o[key][1])])
  prev=img
 result['orbit']=rows
 for mode,keys in [('switch',['start','hold','selected','urn','undo1','undo2','redo1','redo2']),('touch',['start','preview','cancel','again','release','undo','redo','settled'])]:
  d=read(f.with_suffix('.'+mode))
  assert not d.get('issue') and not d['errors'] and d['source']==r['source']
  result[mode]=[[', '.join(format(z,'.2f') for z in d[k][i]) for i in [1,0,2]] for k in keys]
 for k in modes+['late','latecancel','releaseonly','retarget','fresh']:
  t=read(base/(f.stem+'.'+k))
  assert t['source']==matches(f)['output'] and not t.get('issue') and not t['errors'],(k,f)
  result['drag'+k]=[[', '.join(format(z,'.2f') for z in t[x][i]) for i in [1,0,2]] for x in steps]
 for k in ['blur','switch','same']:
  t=read(root/(f.stem+'.'+k))
  assert t['source']==matches(f)['output'] and not t.get('issue') and not t['errors'] and t['trusted'] and t['lost']==(k=='blur'),(k,f)
  result['key'+k]=[[', '.join(format(z,'.2f') for z in t[x][i]) for i in [1,0,2]] for x in ['start','held','returned','next','undo1','undo2','redo1','redo2','opened']]
 for mode in ['scopelist','scopecanvas','scopeclick']:
  t=read(f.with_suffix('.'+mode))
  assert t['source']==r['source'] and not t.get('issue') and not t['errors']
  result[mode]=[[', '.join(format(z,'.2f') for z in t[x][i]) for i in [1,0,2]] for x in ['start','selected','right','left']]
 for kind in ['cold','prior']:
  t=read(f.with_suffix('.'+kind))
  assert t['source']==r['source'] and not t.get('issue') and not t['errors']
  result['scope'+kind]=[[', '.join(format(z,'.2f') for z in t[x][i]) for i in [1,0,2]] for x in ['start','selected','right','left','undo','redo']]
 return result
def images(f):
 r=read(f.with_suffix('.views'))
 result={}
 for mode in views:
  result[mode]=[]
  for j,step in enumerate(r[mode]['steps']):
   raw=f.with_suffix('.'+mode+str(j)+'.jpg').read_bytes()
   assert sha(raw)==step['shot']
   result[mode].append('data:image/jpeg;base64,'+base64.b64encode(raw).decode('ascii'))
 result['orbit']=[]
 for k in ['initial','rotated','right','back']:
  raw=f.with_suffix('.orbit'+k+'.jpg').read_bytes()
  assert sha(raw)==read(f.with_suffix('.orbit'))[k]['shot']
  result['orbit'].append('data:image/jpeg;base64,'+base64.b64encode(raw).decode('ascii'))
 return result
