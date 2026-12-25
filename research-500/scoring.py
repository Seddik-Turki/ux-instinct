from cancel import *
import csv
def inspect(f,m):
 path=folder/(f.stem+'.'+m+'.json');d=read(path);info=matches(f)
 assert d['source']==info['output'] and d['mode']==m and d['spec']==grips[f.stem]['first']
 events=iter(d['events'])
 def expect(kind,k=None):
  assert any(ev[0]==kind and ev[1] and (ev[2] if kind=='visibilitychange' else (ev[4] if kind=='keydown' else ev[3]))==k for ev in events),(path,kind,k)
 expect('keydown','ArrowRight');expect('keydown','z')
 expect('pointerdown',1);expect('pointermove',1)
 if m=='escape':expect('keydown','Escape')
 else:
  assert d['hidden'];expect('visibilitychange',True);expect('visibilitychange',False)
 expect('pointermove',1);expect('pointerup',0);expect('keydown','z')
 assert [ev[5:] for ev in d['events'] if ev[0]=='keydown' and ev[4]=='z']==[[True,False],[True,True]]
 a=d['start']['angles'];b=d['edit']['angles'];u=d['undo']['angles'];h=d['hold']['angles']
 row=dict(app=f.stem,mode=m,arm=info['arm'],errors=len(d['errors']),arrow=b[1]>a[1] and b[0]==a[0],undo=u==a,drag=h[0]!=u[0] and h[1]==u[1])
 pics={}
 for k in stages:
  img=path.with_suffix('.'+k+'.jpg');state=d[k];x,y=state['angles']
  assert not state['hidden'] and sha(img.read_bytes())==state['image']
  pics[m+'.'+k]=img,f'First flap {x:g}° · Second flap {y:g}°'
  if k in ('interrupt','move','release'):row[k]=[x,y]==u
  if k in ('redo','reopen'):row[k]=[x,y]==b
 row['cancelled']=all(row[k] for k in ['drag','interrupt','move','release'])
 row['ok']=not row['errors'] and all(row[k] for k in ['arrow','undo','cancelled','redo','reopen'])
 return pics,row
if __name__=='__main__':
 rows=[]
 for n in cfg:
  if not n.endswith(('prior','control')):continue
  for m in modes:
   if not (folder/f'{n}.{m}.json').exists():continue
   r=inspect(out/(n+'.html'),m)[1];rows.append(r);print(n,m,[k for k,v in r.items() if v is False])
 if len(rows)==16:
  with open('cancel.csv','w',newline='') as g:
   w=csv.DictWriter(g,fieldnames=rows[0]);w.writeheader();w.writerows(rows)

