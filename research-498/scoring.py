from cross import *
import csv
def targetFolder(n):
 return lab/'panels' if n.endswith('sol-control') else folder
def title(k,target):
 if k=='start':return 'Start'
 if k=='reopen':return 'Reopen'
 return ('Undo' if k.startswith('undo') else 'Redo' if k.startswith('redo') else 'Edit')+(' synopsis' if target=='label' else ' flap angle')
def inspect(f,m):
 path=targetFolder(f.stem)/(f.stem+'.'+m+'.json')
 d=read(path);info=matches(f)
 assert d['source']==info['output'] and d['mode']==m
 a=d['start']['angles'];t=d['start']['text'];b=d['second']['angles']
 row=dict(app=f.stem,mode=m,arm=info['arm'],errors=len(d['errors']),focused=True,visible=True,adjusted=b[0]>a[0] and b[1]==a[1],spill=False)
 active=set();pics={};prev=None
 for k,target in order(m):
  r=d[k];assert r['target']==target
  row['focused'] &=r['focus'];row['visible'] &=r['visible']
  if k.startswith('undo'):active.remove(target)
  elif k not in ('start','reopen'):active.add(target)
  txt=r['text'];angles=r['angles']
  if prev and k!='reopen':
   other='text' if target=='left' else 'angles'
   if prev[other]!=r[other]:row['spill']=True
  row[k]=angles==(b if 'left' in active else a) and txt==(marker+t if 'label' in active else t)
  pic=path.with_suffix('.'+k+'.jpg');assert sha(pic.read_bytes())==r['image']
  state='original' if txt==t else 'edited' if txt==marker+t else 'other'
  pics[m+'.'+k]=pic,f"Synopsis {state} · Flaps {angles[0]:g}° / {angles[1]:g}°"
  prev=r
 row['ok']=not row['errors'] and not row['spill'] and row['adjusted'] and row['focused'] and row['visible'] and all(row[k] for k,_ in order(m))
 return pics,row
if __name__=='__main__':
 rows=[]
 for n in cfg:
  if not n.endswith(('prior','control')):continue
  for m in modes:
   if not (targetFolder(n)/f'{n}.{m}.json').exists():continue
   r=inspect(out/(n+'.html'),m)[1];rows.append(r);print(n,m,'spill' if r['spill'] else '-', [k for k,v in r.items() if v is False and k!='spill'])
 if len(rows)==16:
  with open('cross.csv','w',newline='') as g:
   w=csv.DictWriter(g,fieldnames=rows[0]);w.writeheader();w.writerows(rows)

