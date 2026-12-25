from identity import build as revised
from repeat_probe import *
import render449,base64,shutil
base=lab
cases=['fresh','identity']
def version(case):
 return revised() if case=='identity' else prepare('fresh')
names={'commit':'Commit a different character','cancel':'Cancel and keep typing','repeat':'Intentionally repeat the same words'}
labels=dict(writing='Start composing',sent='Peer sends',end='Composition ends',next='Type without clicking',undo='Undo',again='Undo again',redo='Redo',reopen='Reopen')
def steps(mode):
 return [k for k in labels if k!='next' or mode=='cancel']
def records(case):
 for mode in names:
  for i in (1,2):
   path=lab/case/(mode+str(i)+'.json')
   if not path.exists() and case in ['focused','deferred'] and mode=='repeat':continue
   r=read(path)
   f=version(case) if case in cases else lab/case/source.name
   assert r['source']==sha(f.read_bytes()) and mode==r['mode']
   assert r['events'][0][:2]==['compositionstart',True] and any(e[0]=='compositionend' for e in r['events'])
   assert r['writing']['draft']==r['sent']['draft']=='つぎ'
   assert r['writing']['disabled'] and r['sent']['disabled']
   assert all(r[k]['copies']==int(k!='writing') for k in steps(mode))
   text={'cancel':'Next 95','repeat':'Order 84','commit':'次'}[mode]
   target=dict(end='' if mode=='cancel' else text,next=text,undo='',again='',redo=text,reopen=text)
   misses=[k for k in steps(mode) if k in target and (r[k]['draft']!=target[k] or r[k]['disabled']!= (not target[k]) or k!='reopen' and not r[k]['active'])]
   yield path,r,mode,i,misses
def pair(case):
 res={}
 for path,r,mode,i,misses in records(case):
  for k in steps(mode):
   img=path.with_suffix('.'+k+'.jpg')
   assert sha(img.read_bytes())==r[k]['image']
   v=r[k]
   res[path.stem+'.'+k]=img,'Draft · '+(v['draft'] or 'empty')+' · Sent ×'+str(v['copies'])+' · Send '+('disabled' if v['disabled'] else 'enabled')+(' · Focused' if v['active'] else '')
 return res
def audit():
 rows=[]
 for case in ['fresh','deferred','focused','local','identity']:
  pair(case)
  for path,r,mode,i,misses in records(case):
   rows.append([case,mode,i,misses])
  print(case,[(m,miss) for c,m,i,miss in rows if c==case and i==1])
 assert len(rows)==26
 (lab/'scores.json').write_text(json.dumps(rows,indent=2))
if __name__=='__main__':audit()
