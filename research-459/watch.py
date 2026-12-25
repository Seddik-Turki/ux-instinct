from pathlib import Path
import sys
lab=Path(__file__).resolve().parent
sys.path.insert(0,str(lab.parent/'research-449'))
from check import *
folder=lab/'records';folder.mkdir(exist_ok=True)
pre='さくら';commit='桜';anchor='Anchor 37. '
steps=['base','drag','start','preedit','commit','undo','redo','reopen']
def run_case(b,n,field,i=2):
 path=folder/f'{n}.{field}.{i}.json'
 if path.exists():return
 f=out/(n+'.html');assert matches(f)['valid']
 r=dict(app=n,field=field,run=i,source=sha(f.read_bytes()))
 with application(b,f,1280) as (tab,errors):
  r['errors']=errors
  def visit():
   p=tab();p.set_default_timeout(5500);p.bring_to_front();p.wait_for_timeout(810);return p
  def snap(k):
   p.wait_for_timeout(780 if k=='preedit' else 500)
   v=locate(p,n,field)
   log=locate(p,n,'log')
   r[k]=dict(text=val(v) if v.count() else None,angle=angles(p,n),stored=p.evaluate("terms=>terms.map(t=>Object.values(localStorage).filter(x=>x.includes(t)).length)",[anchor.strip(),pre,commit]),sent=log.inner_text().count(anchor.strip()) if log.count() else None,image=sha(p.screenshot(path=path.with_suffix('.'+k+'.jpg'),quality=79)))
  try:
   p=visit();ready(p,n);snap('base')
   gesture(p,grips[n]['left']);snap('drag')
   monitor=p.context.new_cdp_session(p)
   monitor.send('DOMStorage.enable')
   r['writes']=[]
   def observe(e):
    if e['storageId']['isLocalStorage']:
     r['writes'].append([phase,*[t in e['newValue'] for t in (anchor.strip(),pre,commit)]])
   for signal in ['domStorageItemAdded','domStorageItemUpdated']:
    monitor.on('DOMStorage.'+signal,observe)
   phase='anchor'
   insert(p,n,field,anchor);snap('start')
   t=locate(p,n,field)
   t.evaluate("""e=>{window.events459=[];for(let k of ['compositionstart','compositionend','input'])e.addEventListener(k,ev=>events459.push([k,ev.isComposing,ev.data]))}""")
   cd=p.context.new_cdp_session(p)
   phase='preedit'
   cd.send('Input.imeSetComposition',dict(text=pre,selectionStart=len(pre),selectionEnd=len(pre)));snap('preedit')
   phase='commit'
   cd.send('Input.insertText',dict(text=commit));snap('commit')
   r['events']=t.evaluate('()=>window.events459')
   phase='history'
   p.keyboard.press('Control+z');snap('undo')
   p.keyboard.press('Control+Shift+z');snap('redo')
   p.close();p=visit();show(p,n,field).wait_for(state='visible');snap('reopen')
   assert not errors,errors
  except Exception as e:r['issue']=str(e)[:420] or type(e).__name__
 path.with_suffix('.issue' if 'issue' in r else '.json').write_text(json.dumps(r))
 print(n,field,i,r.get('issue') or [(k,r[k]['stored'],str(r[k]['text'])[:16]) for k in steps[2:]],flush=True)
if __name__=='__main__':
 with browser() as b:
  for n in sys.argv[1:] or cfg:
   for field in ('label','chat'):run_case(b,n,field)
