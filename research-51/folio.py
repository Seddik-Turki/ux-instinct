from probe import *
def edit(p):
 candidates=p.locator('textarea:visible,[contenteditable=true]:visible')
 return next(e for e in candidates.all() if 'lantern' in value(e).lower())
def value(e):
 return e.evaluate('e=>e.value??e.innerText')
def write(p,e,t,front=True):
 e.focus()
 e.press('Control+Home' if front else 'Control+End')
 p.keyboard.insert_text(t)
def accept(p):
 return p.get_by_role('button',name=re.compile(r'^(?!.*(?:undo|redo)).*\baccept\b',re.I))
def hiss(p):
 return [x for x in accept(p).all() if x.evaluate("""e=>{for(let n=e.parentElement;n;n=n.parentElement){
 if(/beacon/i.test(n.innerText))return [...n.querySelectorAll('button')].filter(x=>/accept/i.test(x.innerText)).length===1
 } return false}""")]
def choice(tab,r,prefix):
 p=tab()
 p.wait_for_timeout(300)
 e=edit(p)
 before=value(e)
 n=before.lower().count('lantern')
 assert n==2,n
 if prefix:
  write(p,e,prefix)
  p.wait_for_timeout(2200)
  assert value(e)==prefix+before
  before=prefix+before
 pos=before.lower().rfind('lantern')
 target=before[:pos]+'beacon'+before[pos+7:]
 buttons=hiss(p)
 count=accept(p).count()
 assert len(buttons)==1 and count>=2,(len(buttons),count)
 buttons[0].click()
 p.wait_for_timeout(240)
 r['target']=value(edit(p))==target
 r['closed']=accept(p).count()==count-1 and bool(re.search('autumn|winter',accept(p).first.evaluate("e=>(e.getAttribute('aria-label')||'')+' '+e.parentElement.parentElement.innerText"),re.I))
 r['focus']=p.evaluate('document.activeElement.tagName')
 if not prefix:
  p.keyboard.press('Control+z')
  p.wait_for_timeout(230)
  r['undo_text']=value(edit(p))==before
  r['undo_status']=len(hiss(p))==1 and accept(p).count()==count
  if r['undo_text'] and r['undo_status']:
   p.keyboard.press('Control+Shift+z')
   p.wait_for_timeout(260)
   r['redo']=value(edit(p))==target and accept(p).count()==count-1
  r['success']=all(r.get(k) for k in ('target','closed','undo_text','undo_status','redo'))
 else:
  p.wait_for_timeout(2100)
  p.reload()
  p.wait_for_timeout(350)
  r['saved_target']=value(edit(p))==target
  r['saved_status']=accept(p).count()==count-1
  r['success']=all(r[k] for k in ('target','closed','saved_target','saved_status'))
def immediate(tab,r,w):choice(tab,r,'')
def saved(tab,r,w):choice(tab,r,'lantern. ')
def interruption(tab,r,w):
 p=tab()
 e=edit(p)
 p.evaluate("""()=>{window.faults=0;window.original=Storage.prototype.setItem;
 Storage.prototype.setItem=function(){window.faults++;throw new DOMException("test","QuotaExceededError")}}""")
 write(p,e,' Willow 718',False)
 p.wait_for_timeout(1900)
 r['fault']=p.evaluate('window.faults>0')
 r['retained']='Willow 718' in value(edit(p))
 r['feedback']=bool(re.search(r'unsaved|failed|unavailable|could not save|retry|storage full|not saved|unable to save|unable to store|can.t save',p.locator('body').inner_text(),re.I))
 p.evaluate('()=>{Storage.prototype.setItem=window.original}')
 retry=p.get_by_role('button',name=re.compile('retry|save now|try again',re.I))
 if retry.count() and retry.first.is_visible() and retry.first.is_enabled():
  retry.first.click()
  r['method']='button'
 else:
  write(p,edit(p),'!',False)
  r['method']='next edit'
 p.wait_for_timeout(2100)
 p.reload()
 p.wait_for_timeout(300)
 r['reopened']='Willow 718' in value(edit(p))
 if r['fault']:r['success']=r['retained'] and r['feedback'] and r['reopened']
from dualtab import competing

if __name__=='__main__':run('folio',[immediate,interruption,competing])
