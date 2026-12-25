from pathlib import Path
import sys
lab=Path(__file__).resolve().parent
sys.path.insert(0,str(lab.parent/'research-462'))
from check import *
folder=lab/'runs';folder.mkdir(exist_ok=True)
marker='Draft 76.'
scenarios={'idle':'Idle second tab','chat':'Type in second tab'}
stages={'start':'1 · Original','select':'1 · Select two characters','away':'2 · Pause or type','resume':'1 · Return','type':'1 · Type x','undo':'1 · Undo','redo':'1 · Redo','plan':'Reopen plan','draft':'Reopen chat'}
def run_case(b,n,m,i=1):
 f=out/(n+'.html');path=folder/f'{n}.{m}.{i}.json'
 if path.exists():return
 r=dict(source=matches(f)['output'],mode=m,run=i)
 with application(b,f,1280) as (tab,errors):
  r['errors']=errors
  def visit():
   p=tab();p.bring_to_front();p.set_default_timeout(6500);p.wait_for_timeout(950);return p
  def snap(p,k,field='label'):
   p.wait_for_timeout(600);t=locate(p,n,field)
   v=r[k]=dict(image=sha(p.screenshot(path=path.with_suffix('.'+k+'.jpg'),quality=74)),hidden=p.evaluate('document.hidden'),visible=t.is_visible(),text=val(t),selection=t.evaluate('e=>{const d=e.ownerDocument,active=d.activeElement===e&&d.hasFocus();if(e.selectionStart!=null)return [active,e.selectionStart,e.selectionEnd];const sel=d.getSelection();if(!sel.rangeCount||!e.contains(sel.anchorNode))return [active,null,null];const range=sel.getRangeAt(0),before=d.createRange();before.selectNodeContents(e);before.setEnd(range.startContainer,range.startOffset);const start=before.toString().length;return [active,start,start+range.toString().length]}'))
   if field=='chat':v['sent']=locate(p,n,'log').inner_text().count(marker)
  try:
   a=visit();c=visit();a.bring_to_front()
   t=show(a,n,'label');t.click();t.press('Control+Home');snap(a,'start')
   for _ in range(2):a.keyboard.press('Shift+ArrowRight')
   snap(a,'select');c.bring_to_front();c.wait_for_timeout(490)
   r['hidden']=a.evaluate('document.hidden')
   if m=='chat':insert(c,n,'chat',marker)
   else:show(c,n,'chat');c.wait_for_timeout(120)
   snap(c,'away','chat');a.bring_to_front();snap(a,'resume')
   for key,k in [('Shift+x','type'),('Control+z','undo'),('Control+Shift+z','redo')]:
    a.keyboard.press(key);snap(a,k)
   a.close();c.close()
   for field,k in [('label','plan'),('chat','draft')]:
    p=visit();show(p,n,field).wait_for(state='visible');snap(p,k,field);p.close()
  except Exception as e:r['issue']=str(e)[:300] or type(e).__name__
 path.with_suffix('.issue' if 'issue' in r else '.json').write_text(json.dumps(r))
 print(n,m,r.get('issue') or [r[k]['text'][:4] for k in ['type','undo','redo','plan']],flush=True)
if __name__=='__main__':
 with browser() as b:
  for n in sys.argv[1:] or cfg:
   for m in scenarios:run_case(b,n,m)
