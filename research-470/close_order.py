from trial import *
import inspect
folder=lab/'closing'
folder.mkdir(exist_ok=True)
def flags(p):
 s=p.evaluate('JSON.stringify(Object.values(localStorage))')
 return {k:v in s for k,v in markers.items()}
src=inspect.getsource(run_case)
assert src.count('a.close();c.close()')==1
src=src.replace('a.close();c.close()',"""r['pre']=flags(a)
   first,last=(a,c) if run==1 else (c,a)
   first.close();last.wait_for_timeout(450)
   r['mid']=flags(last)
   last.close()""").replace('q=visit();show','q=visit();r.setdefault("post",flags(q));show')
exec(src)
with browser() as b:
 for n in ['show2-astra-control','show2-sol-control','show2-astra-nudge','show2-sol-nudge']:
  for i in [1,2]:
   run_case(b,n,'edit',i)
   r=read(folder/f'{n}.edit.{i}.json')
   print(n,i,[list(r[k].values()) for k in ('pre','mid','post')],flush=True)
