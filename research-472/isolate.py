from trial import *
import inspect
folder=lab/'isolate';folder.mkdir(exist_ok=True)
src=inspect.getsource(run_case)
src=src.replace('a.mouse.move(x+dx+5,y+dy);snap(a,\'late\')',"""if run==3:a.mouse.move(x+dx+5,y+dy)
   snap(a,'late')""").replace("if mode=='hold':a.mouse.up()","if run>=2:a.mouse.up()").replace('v=r[k]=dict(angles=',"""v=r[k]=dict(store=sha(p.evaluate('JSON.stringify(Object.entries(localStorage).sort())').encode()),angles=""")
exec(src)
with browser() as b:
 for n in ['show1-astra-control','show1-sol-control']:
  for i in (1,2,3):
   run_case(b,n,'hold',i)
   p=folder/f'{n}.hold.{i}.json';r=read(p)
   assert not r['errors'] and r['source']==matches(out/(n+'.html'))['output']
   assert r['remote']['angles']==tab_evidence.assess(out/(n+'.html'))[2]['next']
   for k in stages:assert r[k]['image']==sha(p.with_suffix('.'+k+'.jpg').read_bytes())
   assert sum(e[0]=='pointerup' for e in r['events'])==int(i>=2)
   print(n,i,[r[k]['store']==r['remote']['store'] for k in ['resume','late','release','alone','reopen']],r['reopen']['angles'][0],flush=True)
