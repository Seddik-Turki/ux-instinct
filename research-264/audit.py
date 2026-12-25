from study import *
import math
assert json.loads(json.dumps(sign()))==read(root/'freeze.json')
def change_detected(*records):
 return all([i for i in range(3) if r['start'][i]!=r['preview'][i]]==[1] for r in records)
records=[]
for f in sorted(out.glob('show*.html')):
 meta=read(f.with_suffix('.json'))
 assert meta['output']==sha(f.read_bytes()) and meta['hint']==('' if meta['arm']=='control' else get(root/'revised.txt'))
 if not f.with_suffix('.twice').exists() or not (root/'shifts'/(f.stem+'.narrow')).exists():continue
 def fetch(path):
  d=read(path)
  assert not d.get('issue') and not d.get('errors') and d['source']==meta['output'],path
  return d
 for key in ['canvas','list','tab','name','fixed','narrow','unshifted','twice']:
  fetch(f.with_suffix('.'+key))
 assert len(read(f.with_suffix('.layout')))==7
 for w in [320,390,768,1280]:fetch(f.with_suffix('.labels'+str(w)))
 def shift(k):return fetch(root/'shifts'/(f.stem+'.'+k))
 a,d=[fetch(f.with_suffix('.'+k)) for k in ['unshifted','twice']]
 row=dict(name=f.stem,arm=meta['arm'])
 def outcome(x,y):
  if y['release']==y['start']:return 'cancel'
  return 'stable' if math.dist(x['release'][1],y['release'][1])<=.15 else 'changed'
 if not change_detected(a,d):
  row.update(still='no pickup',move='no pickup',resize='no pickup',repeatError=None,twice='no pickup',history=False)
  records.append(row)
  continue
 row['still']=outcome(shift('steady'),shift('shift'))
 row['move']=outcome(shift('fixed'),shift('narrow'))
 row['resize']=outcome(fetch(f.with_suffix('.fixed')),fetch(f.with_suffix('.narrow')))
 row['repeatError']=[round(math.dist(a[k][1],d[k][1]),3) for k in ['move0','move1','end']]
 row['twice']='cancel' if d['cancel'] else 'stable' if max(row['repeatError'])<=.15 else 'changed'
 row['history']=d['history']
 print(*row.values())
 records.append(row)
if len(records)==8:
 Path('continuity.json').write_text(json.dumps(records,indent=2))
