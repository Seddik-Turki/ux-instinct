from pathlib import Path
import sys
base=Path(__file__).resolve().parent/'pending'

from check import *
paths=['wait','escape','switch','competing']
steps='start move undo drag away return release redo reopen'.split()
def test(b,n,m):
 f=out/(n+'.html')
 log=base/(n+'.'+m+'.json')
 if log.exists():return
 r=dict(source=matches(f)['output'],app=n,method=m)
 with application(b,f,1280) as (tab,errors):
  r['errors']=errors
  def visit():
   p=tab();p.bring_to_front();p.wait_for_timeout(780);ready(p,n)
   return p
  def snap(q,k):
   q.wait_for_timeout(430)
   r[k]=dict(angles=angles(q,n),focus=q.evaluate('[document.hidden,document.hasFocus(),document.activeElement.tagName,document.activeElement.id]'),image=sha(q.screenshot(path=log.with_suffix('.'+k+'.jpg'),quality=70)))
  try:
   p=visit()
   p.evaluate("""()=>{window.__events=[];for(const k of ['blur','focus','pointerdown','pointerup','pointercancel','lostpointercapture','keydown','visibilitychange'])window.addEventListener(k,e=>{if(e.target===window||!['blur','focus'].includes(k))window.__events.push([k,e.isTrusted,e.key,e.pointerId,e.target.tagName,document.hidden])},true)}""")
   snap(p,'start');gesture(p,grips[n]['first']);snap(p,'move')
   p.keyboard.press('Control+z');snap(p,'undo')
   if m=='competing':
    q=visit();snap(q,'inherited');p.bring_to_front();p.wait_for_timeout(640)
   x,y,dx,dy=grips[n]['second']
   if m!='wait':gesture(p,[x,y,dx,dy],False)
   snap(p,'drag')
   if m in ['switch','competing']:
    if m=='switch':q=p.context.new_page()
    q.bring_to_front();q.wait_for_timeout(520)
    r['hidden']=p.evaluate('document.hidden && !document.hasFocus()')
    if m=='competing':
     gesture(q,grips[n]['right']);snap(q,'away')
    else:r['away']=None
    p.bring_to_front()
   else:
    if m=='escape':p.keyboard.press('Escape')
    r['away']=None
   snap(p,'return')
   if m!='wait':
    p.mouse.move(x+dx*1.5,y+dy,steps=5);p.mouse.up()
   snap(p,'release');p.keyboard.press('Control+Shift+z');snap(p,'redo')
   r['events']=p.evaluate('window.__events')
   if m in ['switch','competing']:q.close()
   p.close();snap(visit(),'reopen')
  except Exception as e:r['issue']=str(e)[:240]
 log.with_suffix('.issue' if 'issue' in r else '.json').write_text(json.dumps(r))
 print(n,m,r.get('issue') or [r[k]['angles'] for k in steps if r[k]],errors[:1],flush=True)
if __name__=='__main__':
 with browser() as b:
  for n in cfg:
   if n.endswith('control') or sys.argv[1:] and n not in sys.argv[1:]:continue
   for m in paths:test(b,n,m)
