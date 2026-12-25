from pathlib import Path
import sys
lab=Path(__file__).resolve().parent
sys.path.insert(0,str(lab.parent/'research-449'))
from check import *
folder=lab/'clicked';folder.mkdir(exist_ok=True)
steps=['start','still','in1','in2','out1','out2','after','reopen']
def run_case(b,n,field):
 path=folder/f'{n}.{field}.json'
 if path.exists():return
 f=out/(n+'.html');assert matches(f)['valid']
 a,c=grips[n]['left'],grips[n]['right']
 x,y=a[:2] if field=='wing' else [(i+j)//2 for i,j in zip(a[:2],c[:2])]
 r=dict(app=n,field=field,point=[x,y],source=sha(f.read_bytes()))
 with application(b,f,1280) as (tab,errors):
  r['errors']=errors
  def visit():
   p=tab();p.set_default_timeout(8500);p.bring_to_front();p.wait_for_timeout(800);ready(p,n)
   p.mouse.move(x,y);return p
  def snap(k):
   p.wait_for_timeout(590)
   r[k]=dict(angle=angles(p,n),scroll=p.evaluate('[scrollX,scrollY]'),image=sha(p.screenshot(path=path.with_suffix('.'+k+'.jpg'),quality=88)))
  try:
   p=visit()
   p.evaluate("""()=>{window.audit460=[];addEventListener('wheel',e=>{const t=e.target.closest('canvas,svg')||e.target;const a=[e.isTrusted,e.deltaY,e.clientX,e.clientY,t.tagName];audit460.push(a);setTimeout(()=>a.push(e.defaultPrevented),0)},{capture:true,passive:true})}""")
   p.mouse.click(x,y);p.wait_for_timeout(520);r['focus']=p.evaluate('document.activeElement.tagName')
   snap('start');snap('still')
   for k,d in zip(steps[2:6],[-120,-120,120,120]):
    p.mouse.wheel(0,d);snap(k)
   snap('after');r['events']=p.evaluate('window.audit460')
   p.close();p=visit();snap('reopen')
   assert not errors,errors
  except Exception as e:r['issue']=str(e)[:420] or type(e).__name__
 path.with_suffix('.issue' if 'issue' in r else '.json').write_text(json.dumps(r))
 print(n,field,r.get('issue') or r['events'][:1],flush=True)
if __name__=='__main__':
 with browser() as b:
  for n in sys.argv[1:] or cfg:
   for field in ('center',):run_case(b,n,field)

