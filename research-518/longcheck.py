from chatcheck import *
import chatcheck,history,common,extra
exec(common.source.replace('timeout=16000','timeout=180000'),vars(extra))
chatcheck.application=extra.application
history.application=extra.application
def retry(b,n,f,kind):
 p=dest/f'{n}-{f.stem}-{kind}.json'
 if p.exists():
  if not read(p).get('issue'):return
  p.rename(p.with_suffix('.short-timeout'))
 if kind=='traverse':history.trial(b,n,f)
 else:run(b,n,f,kind)
with browser() as b:
 for n,_,_,_,f,r in jobs():
  if n==516 and f.stem=='show2-astra-control':
   for kind in ('resize','keyboard','outside','room','insert','typing','traverse','same','replace','retype'):
    print(time.strftime('%H:%M:%S'),kind,flush=True)
    retry(b,n,f,kind)
