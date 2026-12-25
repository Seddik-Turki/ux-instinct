from pathlib import Path
import sys
lab=Path(__file__).resolve().parent

from check import *
folder=lab/'front';folder.mkdir(exist_ok=True)
first='Cue 64';second='Cue 27'
modes={'idle':'Leave the other tab idle','replace':'Replace while held','change':'Retype original while held'}
stages={'draft':'1 · Type draft','shared':'2 · Open chat','press':'1 · Hold Send','pending':'2 · Wait or replace','retype':'2 · Wait or retype','resume':'1 · Return','release':'1 · Release over Send','reopen':'Reopen','fresh':'Send remaining draft','final':'Reopen again'}
def source(n):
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
   c.evaluate("()=>{window.inputs=[];addEventListener('input',e=>inputs.push([document.hidden,e.isTrusted,e.target.value]),true)}")
   a.bring_to_front();a.wait_for_timeout(520)
   send=locate(a,n,'send')
   send.scroll_into_view_if_needed();a.wait_for_timeout(270)
   box=send.bounding_box()
   assert box and send.is_enabled()
   send.evaluate('''e=>{let w=e.ownerDocument.defaultView;w.observed480=[];for(const k of ['pointerdown','pointerup','pointercancel','click','visibilitychange'])w.addEventListener(k,ev=>w.observed480.push([k,ev.isTrusted,e.ownerDocument.hidden,e.contains(ev.target),ev.buttons]),true)}''')
   x,y=box['x']+box['width']/2,box['y']+box['height']/2
   a.evaluate('''()=>{window.writes492=[];addEventListener("storage",e=>writes492.push([e.isTrusted,document.hidden,e.newValue?.includes("Cue 27")??false,e.newValue?.includes("Cue 64")??false]))}''')
   a.evaluate("()=>{window.lostFocus=0;addEventListener('blur',()=>lostFocus++)}")
   a.mouse.move(x,y);a.mouse.down();snap(a,'press')
   c.wait_for_timeout(500)
   r['hidden']=a.evaluate('document.hidden')
   if m!='idle':
    t=locate(c,n,'chat');t.evaluate('e=>{e.focus();e.select()}');c.keyboard.insert_text(second)
   else:c.wait_for_timeout(160)
   snap(c,'pending')
   r['seen']=val(locate(a,n,'chat'))
   if m=='change':
    t=locate(c,n,'chat');t.evaluate('e=>{e.focus();e.select()}');c.keyboard.insert_text(first)
   else:c.wait_for_timeout(160)
   snap(c,'retype')
   r['inputs']=c.evaluate('inputs')
   snap(a,'resume')
   r['writes']=a.evaluate('writes492')
   a.mouse.up();snap(a,'release')
   r['blur']=a.evaluate('lostFocus')
   r['events']=send.evaluate('e=>e.ownerDocument.defaultView.observed480')
   a.close();c.close()
   q=visit();snap(q,'reopen')
   btn=locate(q,n,'send')
   r['freshClick']=m!='idle' and r['reopen']['text']==(second if m=='replace' else first) and not r['reopen']['sent'] and not r['reopen']['other'] and btn.is_visible() and btn.is_enabled()
   if r['freshClick']:btn.click()
   snap(q,'fresh');q.close()
   q=visit();snap(q,'final');q.close()
  except Exception as exc:r['issue']=str(exc)[:400] or type(exc).__name__
 path.with_suffix('.issue' if 'issue' in r else '.json').write_text(json.dumps(r))
 print(path.stem,r.get('issue') or [r[k]['text'] for k in stages if k in r],flush=True)
if __name__=='__main__':
 with browser() as b:
  for n in sys.argv[1:] or cfg:
   for i in [1]:
    for m in modes:run_case(b,n,m,i)
