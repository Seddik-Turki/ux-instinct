import sys
from pathlib import Path
lab=Path(__file__).resolve().parent
sys.path.append(str(lab.parent/'research-488'))
from check import *
folder=lab/'cancel';folder.mkdir(exist_ok=True)
modes={'escape':'Press Escape','away':'Switch tabs'}
stages={'start':'Focus second slider','edit':'Right arrow','undo':'Undo','hold':'Drag first flap','interrupt':'Interrupt drag','move':'Move again','release':'Release','redo':'Redo on second slider','reopen':'Reopen'}
def run_case(b,n,m):
 f=out/(n+'.html');path=folder/f'{n}.{m}.json'
 if path.exists():return
 spec=grips[n]['first']
 r=dict(source=matches(f)['output'],mode=m,spec=spec)
 with application(b,f,1280) as (tab,errors):
  r['errors']=errors
  def visit():
   p=tab();p.bring_to_front();p.set_default_timeout(6800);p.wait_for_timeout(1050);ready(p,n);return p
  def snap(k):
   a.wait_for_timeout(580)
   r[k]=dict(angles=angles(a,n),image=sha(a.screenshot(path=path.with_suffix('.'+k+'.jpg'),quality=76)),hidden=a.evaluate('document.hidden'))
  try:
   a=visit()
   if m=='away':
    c=a.context.new_page();a.bring_to_front();a.wait_for_timeout(440)
   a.evaluate("""()=>{window.audit500=[];for(const k of ['keydown','pointerdown','pointermove','pointerup','pointercancel','visibilitychange'])addEventListener(k,e=>audit500.push([k,e.isTrusted,document.hidden,e.buttons,e.key,e.ctrlKey,e.shiftKey]),true)}""")
   t=locate(a,n,'right');t.focus();snap('start')
   assert t.evaluate('e=>e===document.activeElement')
   a.keyboard.press('ArrowRight');snap('edit')
   a.keyboard.press('Control+z');snap('undo')
   gesture(a,spec,False);snap('hold')
   if m=='away':
    c.bring_to_front();c.wait_for_timeout(670);r['hidden']=a.evaluate('document.hidden');a.bring_to_front()
   else:a.keyboard.press('Escape')
   snap('interrupt');x,y,dx,dy=spec
   a.mouse.move(x+dx+5,y+dy);snap('move');a.mouse.up();snap('release')
   t.focus();assert t.evaluate('e=>e===document.activeElement')
   a.keyboard.press('Control+Shift+z');snap('redo')
   r['events']=a.evaluate('audit500')
   if m=='away':c.close()
   a.close();a=visit();snap('reopen');a.close()
  except Exception as e:r['issue']=str(e)[:350] or type(e).__name__
 path.with_suffix('.issue' if 'issue' in r else '.json').write_text(json.dumps(r))
 print(n,m,r.get('issue') or [r[k]['angles'] for k in stages],flush=True)
if __name__=='__main__':
 with browser() as b:
  for n in sys.argv[1:] or cfg:
   if n.endswith(('prior','control')):
    for m in modes:run_case(b,n,m)

