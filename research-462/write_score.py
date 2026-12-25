from writing import *
import csv
from collections import Counter
titles=['Open workspace','Move left wing','Type anchor','Start composing','Confirm character','Undo','Redo','Reopen']
def options():
 return ''.join('<optgroup label="'+title+'">'+''.join(f'<option value="{key}.{k}">{desc}</option>' for k,desc in zip(steps,titles,strict=True))+'</optgroup>' for key,title in [('label','Lighting plan'),('chat','Chat')])
def load(f,key,i):
 path=folder/f'{f.stem}.{key}.{i}.json'
 r=trace462(path)
 assert r['app']==f.stem and r['field']==key and r['source']==matches(f)['output'] and r['run']==i and reviewed462(r)
 for k in steps:assert r[k]['image']==sha(path.with_suffix('.'+k+'.jpg').read_bytes())
 return r,path
def pair(f,broken):
 assert not broken
 pics={}
 for key in ['label','chat']:
  r,path=load(f,key,1)
  for k in steps:
   v=r[k];s=v['text'] or ''
   tag='provisional' if pre in s else 'confirmed' if commit in s else 'anchor' if anchor.strip() in s else 'initial or empty'
   a,b,c=v['stored']
   saved=', '.join(w for w,count in [('anchor',a),('provisional',b),('confirmed',c)] if count) or 'no marker'
   pics[key+'.'+k]=path.with_suffix('.'+k+'.jpg'),f'Field · {tag} | Local storage · {saved} | Doors · {v["angle"][0]:g}° / {v["angle"][1]:g}°'
 return pics
def grade(f,key,i):
 r,path=load(f,key,i)
 def value(k):return r[k]['text'] or ''
 start=value('start')
 events=[e[0] for e in r['events'] or []]
 expected=start.replace(anchor,anchor+commit,1)
 eligible=anchor in start and value('preedit')==start.replace(anchor,anchor+pre,1) and 'compositionstart' in events and 'compositionend' in events
 a,b=r['base']['angle'],r['drag']['angle']
 moved=a[0]!=b[0] and a[1]==b[1]
 persisted=bool(r['commit']['stored'][2])
 d=dict(app=f.stem,arm=matches(f)['arm'],field=key,run=i,eligible=eligible,exposed=bool(r['preedit']['stored'][1]),saved=persisted,committed=value('commit')==expected,undo=value('undo')==start,redo=value('redo')==expected,reopen=value('reopen')==expected,moved=moved,pose=moved and all(r[k]['angle']==b for k in steps[2:]),sent=any(r[k]['sent'] for k in steps[2:]))
 d['whole']=eligible and not d['exposed'] and not d['sent'] and all(d[k] for k in ['committed','undo','redo','reopen','pose','saved'])
 if 'writes' in r:
  d.update(writePre=any(x[2] for x in r['writes']),writeFinal=any(x[3] for x in r['writes']))
  d['whole'] &= not d['writePre']
 return d
def audit(i):
 rows=[]
 for n in cfg:
  for key in ['label','chat']:
   if not (folder/f'{n}.{key}.{i}.json').exists():continue
   r=grade(out/(n+'.html'),key,i)
   rows.append(r)
   if not r['eligible'] or not r['pose']:print(n,key,'eligible',r['eligible'],'pose',r['pose'])
 if not rows:return
 for field in ('label','chat'):
  for arm in ('control','prior','nudge'):
   sub=[r for r in rows if r['field']==field and r['arm']==arm]
   print(field,arm,len(sub),[sum(r[k] for r in sub) for k in list(rows[0])[4:]])
 if len(rows)==24:
  with open(f'metrics{i}.csv','w',newline='') as h:
   w=csv.DictWriter(h,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
if __name__=='__main__':
 for i in (1,2):audit(i)

