from pathlib import Path
import sys
lab=Path(__file__).resolve().parent
sys.path.insert(0,str(lab.parent/'research-475'))
from check import *
folder=lab/'runs';folder.mkdir(exist_ok=True)
first='Dowel 64';second='Oak 27'
modes={'direct':'Type after returning','click':'Click before typing'}
stages={'draft':'1 · Start draft','shared':'2 · Open chat','send':'2 · Send if available','resume':'1 · Return','next':'1 · Type next draft','undo':'1 · Undo','again':'1 · Undo again','redo':'1 · Redo','reopen':'Reopen'}
def source(n):
 if n=='repair':return lab.parent/'research-476/rebind/show1-astra-nudge.html'
 return out/(n+'.html')
def run_case(b,key,m,i=1):
 path=folder/f'{key}.{m}.{i}.json'
 if path.exists():return
 f=source(key);n=f.stem
 r=dict(source=matches(f)['output'],mode=m,run=i)
 with application(b,f,1280) as (tab,errors):
  r['errors']=errors
  def visit():
   p=tab();p.bring_to_front();p.set_default_timeout(6500);p.wait_for_timeout(910)
   show(p,n,'chat').wait_for(state='visible');return p
  def snap(p,k):
   p.wait_for_timeout(620)
   t=locate(p,n,'chat');log=locate(p,n,'log')
   thread=log.inner_text() if log.count() else ''
   r[k]=dict(text=val(t),active=t.evaluate('e=>e===e.ownerDocument.activeElement&&e.ownerDocument.hasFocus()'),hidden=p.evaluate('document.hidden'),visible=t.is_visible(),sent=thread.count(first),other=thread.count(second),image=sha(p.screenshot(path=path.with_suffix('.'+k+'.jpg'),quality=74)))
  try:
   a=visit();insert(a,n,'chat',first);snap(a,'draft')
   c=visit();snap(c,'shared')
   r['hidden']=a.evaluate('document.hidden')
   send=locate(c,n,'send')
   r['attempt']=r['shared']['text']==first and send.is_visible() and send.is_enabled()
   if r['attempt']:send.click()
   snap(c,'send')
   a.bring_to_front();snap(a,'resume')
   if r['send']['sent']==1 and r['attempt']:
    if m=='click':locate(a,n,'chat').click()
    a.keyboard.insert_text(second);snap(a,'next')
    for k,key in [('undo','Control+z'),('again','Control+z'),('redo','Control+Shift+z')]:
     a.keyboard.press(key);snap(a,k)
   c.close();a.close()
   q=visit();snap(q,'reopen');q.close()
  except Exception as exc:r['issue']=str(exc)[:400] or type(exc).__name__
 path.with_suffix('.issue' if 'issue' in r else '.json').write_text(json.dumps(r))
 print(path.stem,r.get('issue') or [r[k]['text'] for k in stages if k in r],flush=True)
if __name__=='__main__':
 with browser() as b:
  for n in sys.argv[1:] or cfg:
   for m in modes:run_case(b,n,m)
