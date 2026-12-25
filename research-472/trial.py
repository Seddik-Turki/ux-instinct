from pathlib import Path
import sys
lab=Path(__file__).resolve().parent
sys.path.insert(0,str(lab.parent/'research-462'))
from check import *
folder=lab/'runs';folder.mkdir(exist_ok=True)
import tab_evidence
scenarios={'hover':'Hover before switching','hold':'Hold before switching'}
stages={'start':'1 · Start','hold':'1 · Hover or hold','before':'2 · Before arrow','remote':'2 · Right arrow','resume':'1 · Return','late':'1 · Move again','release':'1 · Release or wait','alone':'1 · Close other tab','reopen':'Reopen'}
def run_case(b,n,mode,run=1):
 f=out/(n+'.html');path=folder/f'{n}.{mode}.{run}.json'
 if path.exists():return
 spec=grips[n]['first'];r=dict(source=matches(f)['output'],mode=mode,run=run,spec=spec)
 with application(b,f,1280) as (tab,errors):
  r['errors']=errors
  def visit():
   p=tab();p.bring_to_front();p.set_default_timeout(6500);p.wait_for_timeout(830);return p
  def snap(p,k,field=None):
   p.wait_for_timeout(550)
   v=r[k]=dict(angles=angles(p,n),image=sha(p.screenshot(path=path.with_suffix('.'+k+'.jpg'),quality=74)),hidden=p.evaluate('document.hidden'))
  try:
   a=visit();c=visit();a.bring_to_front();ready(a,n);snap(a,'start')
   a.evaluate("""()=>{window.history470=[];for(const k of ['pointerdown','pointermove','pointerup','pointercancel','blur','focus','visibilitychange'])addEventListener(k,e=>history470.push([k,e.isTrusted,document.hidden,e.buttons,e.clientX,e.clientY]),true)}""")
   x,y,dx,dy=spec
   if mode=='hold':gesture(a,spec,False)
   else:a.mouse.move(x,y);a.mouse.move(x+dx,y+dy,steps=12)
   snap(a,'hold')
   c.bring_to_front();c.wait_for_timeout(480)
   _,k,d=tab_evidence.assess(f)
   c.evaluate("window.keys472=[];addEventListener('keydown',e=>keys472.push([e.key,e.isTrusted,document.hidden]),true)")
   for _ in range(int(k)+1):c.keyboard.press('Tab');c.wait_for_timeout(95)
   snap(c,'before')
   c.keyboard.press('ArrowRight');snap(c,'remote')
   r['keys']=c.evaluate('keys472')
   a.bring_to_front();snap(a,'resume')
   a.mouse.move(x+dx+5,y+dy);snap(a,'late')
   if mode=='hold':a.mouse.up()
   snap(a,'release');r['events']=a.evaluate('history470')
   c.close();snap(a,'alone');a.close()
   q=visit();snap(q,'reopen');q.close()
  except Exception as e:r['issue']=str(e)[:420] or type(e).__name__
 path.with_suffix('.issue' if 'issue' in r else '.json').write_text(json.dumps(r))
 print(n,mode,r.get('issue') or [r[k]['angles'][0] for k in stages],len(errors),flush=True)
if __name__=='__main__':
 with browser() as b:
  for n in sys.argv[1:] or cfg:
   for m in scenarios:run_case(b,n,m)
