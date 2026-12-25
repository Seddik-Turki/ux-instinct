from pathlib import Path
import sys
lab=Path(__file__).resolve().parent
sys.path.insert(0,str(lab.parent/'research-462'))
from check import *
folder=lab/'tracked';folder.mkdir(exist_ok=True)
import tab_evidence
scenarios={'idle':'Wait in second tab','round':'Right then Left in second tab'}
stages={'start':'1 · Before arrow','edit':'1 · Right','before':'2 · Before arrows','out':'2 · Right or wait','back':'2 · Left or wait','resume':'1 · Return','undo':'1 · Undo','alone':'1 · Close other tab','reopen':'Reopen'}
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
  def focus(p):
   _,k,d=tab_evidence.assess(f)
   p.evaluate("window.keys473=[];for(const k of ['keydown','visibilitychange'])addEventListener(k,e=>keys473.push([e.key||k,e.isTrusted,document.hidden]),true)")
   for _ in range(26):
    p.keyboard.press('Tab');p.wait_for_timeout(95)
    item=p.evaluate("""()=>{const e=document.activeElement; return [e.tagName,e.id,e.type,e.getAttribute('role'),e.getAttribute('aria-label')||e.title||e.innerText?.slice(0,28)||'']}""")
    target=d['item']
    if item[:4]==target[:4] and (item[1] or re.sub(r'[0-9.]+','',item[4])==re.sub(r'[0-9.]+','',target[4])):
     r.setdefault('targets',[]).append(item);return
   raise ValueError('Missing target')
  try:
   a=visit();focus(a);snap(a,'start')
   a.keyboard.press('ArrowRight');snap(a,'edit')
   c=visit();focus(c);snap(c,'before')
   for k,key in [('out','ArrowRight'),('back','ArrowLeft')]:
    if mode=='round':c.keyboard.press(key)
    snap(c,k)
   r['keys']=c.evaluate('keys473')
   a.bring_to_front();snap(a,'resume')
   a.keyboard.press('Control+z');snap(a,'undo')
   r['events']=a.evaluate('keys473')
   c.close();snap(a,'alone');a.close()
   q=visit();snap(q,'reopen');q.close()
  except Exception as e:r['issue']=str(e)[:420] or type(e).__name__
 path.with_suffix('.issue' if 'issue' in r else '.json').write_text(json.dumps(r))
 print(n,mode,r.get('issue') or [r[k]['angles'][0] for k in stages],len(errors),flush=True)
if __name__=='__main__':
 with browser() as b:
  for n in sys.argv[1:] or cfg:
   for m in scenarios:run_case(b,n,m)
