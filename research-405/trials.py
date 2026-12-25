from natural import browser
from pathlib import Path
import sys,json
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'research-404'))
from score import *
data=here/'captures';data.mkdir(exist_ok=True)
stages={'return':['start','drag','back','release','reload'],'close':['start','drag','reopen']}
def trial(b,n,m):
 path=data/(n+'.'+m+'.json')
 if path.exists():return
 f=out/(n+'.html')
 with application(b,f,1280) as (tab,errors):
  r=dict(source=matches(f)['output'],errors=errors,app=n,mode=m)
  def snap(k):
   p.wait_for_timeout(250)
   r[k]=dict(angles=angles(p,n),values=readall(p,n),sha=sha(p.screenshot(path=path.with_suffix('.'+k+'.jpg'),quality=76)))
  try:
   p=tab();z=p.context.new_page();p.bring_to_front();p.wait_for_timeout(800)
   for k,t in zip(fields,['Steel clamp. ','Check clearance. ','Test the shade.']):insert(p,n,k,t)
   p.evaluate('window.scrollTo(0,0)');p.wait_for_timeout(380);snap('start')
   p.evaluate("""()=>{window.__trace=[];for(const k of ['blur','focus','visibilitychange','pointerdown','pointerup','pointercancel','lostpointercapture'])window.addEventListener(k,e=>{if(e.target===window||e.target===document||k.includes('pointer'))window.__trace.push([k,e.isTrusted,document.visibilityState,document.hasFocus(),performance.now()])},true)}""")
   x,y,dx,dy=grips[n]['upper']
   gesture(p,[x,y,dx,dy]);snap('drag')
   z.bring_to_front();z.wait_for_timeout(500)
   r['hidden']=p.evaluate('({events:window.__trace,hidden:document.hidden,focus:document.hasFocus()})')
   r['hiddenAngles']=angles(p,n)
   if m=='return':
    p.bring_to_front();snap('back')
    p.mouse.move(x+dx*1.25,y+dy*1.25,steps=5);p.mouse.up();snap('release')
    r['events']=p.evaluate('window.__trace')
    p.reload(timeout=20000);p.wait_for_timeout(900);snap('reload')
   else:
    p.close(run_before_unload=False);p=tab();p.wait_for_timeout(900);snap('reopen')
   h=r['hidden'];events=h['events']
   r['observed']=h['hidden'] and not h['focus'] and any(e[0]=='visibilitychange' and e[1] and e[2]=='hidden' for e in events)
   r['moved']=abs(r['drag']['angles'][1]-r['start']['angles'][1])>2
   r['pose']=all(same(r[k]['angles'],r['start']['angles']) for k in stages[m][2:])
   r['prose']=all(r[k]['values'][:2]==r['start']['values'][:2] for k in stages[m][2:])
   r['draft']=all(r[k]['values'][2]==r['start']['values'][2] for k in stages[m][2:])
  except Exception as e:r['issue']=str(e)[:330]
  path.with_suffix('.issue' if 'issue' in r else '.json').write_text(json.dumps(r))
  print(n,m,r.get('issue') or [r[k] for k in ('observed','moved','pose','prose','draft')],errors,flush=True)
if __name__=='__main__':
 with browser() as b:
  for n in sys.argv[1:] or cfg:
   for m in stages:trial(b,n,m)

