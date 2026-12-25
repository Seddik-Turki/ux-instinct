from pathlib import Path
import sys
lab=Path(__file__).resolve().parent
sys.path.insert(0,str(lab.parent/'research-456'))
from compare import *
def run(b,f,mode,i):
 path=lab/f.parent.name/(mode+str(i)+'.json')
 if path.exists():return
 path.parent.mkdir(exist_ok=True)
 r=dict(source=sha(f.read_bytes()),mode=mode)
 with application(b,f,1280) as (tab,errors):
  def visit():
   p=tab();p.bring_to_front();p.set_default_timeout(5000);p.wait_for_timeout(670)
   show(p,stem,'chat').wait_for(state='visible');return p
  a=visit();insert(a,stem,'chat','Order 84');a.wait_for_timeout(480)
  c=visit();assert val(show(c,stem,'chat'))=='Order 84'
  a.bring_to_front();a.wait_for_timeout(550)
  t=show(a,stem,'chat');t.click();t.press('Control+a')
  events=[];a.on('console',lambda m:events.append(json.loads(m.text[4:])) if m.text.startswith('ime:') else None)
  t.evaluate("""el=>{window.audit=[];for(let k of ['compositionstart','compositionend','input'])el.addEventListener(k,e=>console.log('ime:'+JSON.stringify([k,e.isTrusted,e.isComposing,el.value,e.data])))}""")
  cd=a.context.new_cdp_session(a)
  def compose(x):
   cd.send('Input.imeSetComposition',dict(text=x,selectionStart=len(x),selectionEnd=len(x)))
  def snap(k):
   a.wait_for_timeout(500)
   r[k]=dict(draft=val(t),active=t.evaluate('e=>e===document.activeElement'),disabled=locate(a,stem,'send').is_disabled(),copies=locate(a,stem,'log').inner_text().count('Order 84'),image=sha(a.screenshot(path=path.with_suffix('.'+k+'.jpg'),quality=78)))
  compose('つぎ');snap('writing')
  assert r['writing']['draft']=='つぎ'
  locate(c,stem,'send').evaluate('e=>e.click()')
  snap('sent')
  assert r['sent']['copies']==1 and r['sent']['draft']=='つぎ'
  if mode!='cancel':cd.send('Input.insertText',dict(text='Order 84' if mode=='repeat' else '次'))
  else:compose('')
  snap('end');r['events']=events
  if mode=='cancel':
   a.keyboard.insert_text('Next 95');snap('next')
  for k,key in [('undo','Control+z'),('again','Control+z'),('redo','Control+Shift+z')]:
   a.keyboard.press(key);snap(k)
  c.close();a.close();a=visit();t=show(a,stem,'chat');snap('reopen')
  assert not errors,errors
  path.write_text(json.dumps(r))
  print(f.parent.name,mode,i,r['events'],[(k,v['draft'],v['disabled']) for k,v in r.items() if type(v)==dict],flush=True)
if __name__=='__main__':
 with browser() as b:
  for i in range(1,3):
   for mode in ('commit','cancel'):
    for case in sys.argv[1:] or ['fresh']:run(b,prepare(case),mode,i)


