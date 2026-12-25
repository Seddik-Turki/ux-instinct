from pathlib import Path
import sys
lab=Path(__file__).resolve().parent
sys.path.insert(0,str(lab.parent/'research-462'))
from check import *
folder=lab/'runs';folder.mkdir(exist_ok=True)
markers={'label':'Plan 47.', 'essay':'Rope 58.', 'chat':'Draft 69.'}
scenarios={'pause':'Pause after return','edit':'Edit plan after return'}
stages={'draft':'1 · Leave chat draft','start':'1 · Ready','hold':'1 · Hold door','remote':'2 · Add rigging note','resume':'1 · Return','late':'1 · Release late','action':'1 · Pause or edit','essay':'Reopen rigging','label':'Reopen plan','chat':'Reopen chat'}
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
   if field:
    t=locate(p,n,field)
    v.update(field=field,text=val(t),visible=t.is_visible())
    if field=='chat':
     log=locate(p,n,'log')
     v['sent']=log.inner_text().count(markers['chat']) if log.count() else 0
  try:
   a=visit();c=visit();a.bring_to_front();a.wait_for_timeout(450)
   insert(a,n,'chat',markers['chat']);snap(a,'draft','chat')
   show(a,n,'label').wait_for(state='visible');ready(a,n);snap(a,'start','label')
   a.evaluate("""()=>{window.history470=[];for(const k of ['pointerdown','pointermove','pointerup','pointercancel','blur','focus','visibilitychange'])addEventListener(k,e=>history470.push([k,e.isTrusted,document.hidden,e.buttons,e.clientX,e.clientY]),true)}""")
   gesture(a,spec,False);snap(a,'hold')
   c.bring_to_front();c.wait_for_timeout(580)
   insert(c,n,'essay',markers['essay']+' ');snap(c,'remote','essay')
   a.bring_to_front();snap(a,'resume')
   x,y,dx,dy=spec;a.mouse.move(x+dx+5,y+dy);a.mouse.up();snap(a,'late')
   r['events']=a.evaluate('history470')
   if mode=='edit':insert(a,n,'label',markers['label']+' ')
   else:a.wait_for_timeout(250)
   snap(a,'action','label')
   a.close();c.close()
   for field in ('essay','label','chat'):
    q=visit();show(q,n,field).wait_for(state='visible');snap(q,field,field);q.close()
  except Exception as e:r['issue']=str(e)[:420] or type(e).__name__
 path.with_suffix('.issue' if 'issue' in r else '.json').write_text(json.dumps(r))
 print(n,mode,r.get('issue') or [markers[k] in r[k]['text'] for k in markers],len(errors),flush=True)
if __name__=='__main__':
 with browser() as b:
  for n in sys.argv[1:] or cfg:
   for m in scenarios:run_case(b,n,m)
