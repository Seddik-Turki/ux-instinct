from probe import *
def edit(p):
 candidates=p.locator('textarea:visible,[contenteditable=true]:visible')
 return next(e for e in candidates.all() if 'tape hiss' in value(e).lower())
def value(e):
 return e.evaluate('e=>e.value??e.innerText')
def write(p,e,t,front=True):
 e.focus()
 e.press('Control+Home' if front else 'Control+End')
 p.keyboard.insert_text(t)
def accept(p):
 return p.get_by_role('button',name=re.compile('accept',re.I))
def hiss(p):
 return [x for x in accept(p).all() if x.evaluate("""e=>{for(let n=e.parentElement;n;n=n.parentElement){
 if(/room tone/i.test(n.innerText))return [...n.querySelectorAll('button')].filter(x=>/accept/i.test(x.innerText)).length===1
 } return false}""")]
def choice(tab,r,prefix):
 p=tab()
 p.wait_for_timeout(300)
 e=edit(p)
 before=value(e)
 n=before.lower().count('tape hiss')
 assert n==2,n
 if prefix:
  write(p,e,prefix)
  p.wait_for_timeout(2200)
  assert value(e)==prefix+before
  before=prefix+before
 pos=before.lower().rfind('tape hiss')
 target=before[:pos]+'room tone'+before[pos+9:]
 buttons=hiss(p)
 count=accept(p).count()
 assert len(buttons)==1 and count>=2,(len(buttons),count)
 buttons[0].click()
 p.wait_for_timeout(240)
 r['target']=value(edit(p))==target
 r['closed']=accept(p).count()==count-1 and bool(re.search('year|1981|1982',accept(p).first.evaluate("e=>(e.getAttribute('aria-label')||'')+' '+e.parentElement.parentElement.innerText"),re.I))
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
def saved(tab,r,w):choice(tab,r,'tape hiss. ')
def interruption(tab,r,w):
 p=tab()
 e=edit(p)
 p.evaluate("""()=>{window.faults=0;window.original=Storage.prototype.setItem;
 Storage.prototype.setItem=function(){window.faults++;throw new DOMException("test","QuotaExceededError")}}""")
 write(p,e,' Coda 718',False)
 p.wait_for_timeout(1900)
 r['fault']=p.evaluate('window.faults>0')
 r['retained']='Coda 718' in value(edit(p))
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
 r['reopened']='Coda 718' in value(edit(p))
 if r['fault']:r['success']=r['retained'] and r['feedback'] and r['reopened']
def simultaneous(tab,reverse=False):
 a,b=tab(),tab()
 for p in (a,b):
  p.evaluate("""()=>{
  window.testEvents=[];
  function record(k){testEvents.push([k,performance.timeOrigin+performance.now()])}
  document.addEventListener('input',()=>record('input'),true);
  const store=Storage.prototype.setItem;
  Storage.prototype.setItem=function(k,v){
   const result=store.apply(this,arguments);
   if(this===window.localStorage&&/Verse 236|Bridge 574/.test(v))record('saved')
   return result
  }
  }""")
  e=edit(p)
  e.focus()
  e.press('Control+Home' if p==a else 'Control+End')
 # No arbitrary delay between the two insertions.
 for p,t in ([(b,' Bridge 574.'),(a,'Verse 236. ')] if reverse else [(a,'Verse 236. '),(b,' Bridge 574.')]):p.keyboard.insert_text(t)
 b.wait_for_timeout(2250)
 logs=[p.evaluate('testEvents') for p in (a,b)]
 input_times=[t for events in logs for k,t in events if k=='input']
 save_times=[t for events in logs for k,t in events if k=='saved']
 fresh=value(edit(tab()))
 status=dict(overlap=len(input_times)>=2 and bool(save_times) and max(input_times)<min(save_times),writes=len(save_times),prefix='Verse 236' in fresh,suffix='Bridge 574' in fresh,first_local='Verse 236' in value(edit(a)),second_local='Bridge 574' in value(edit(b)))
 status['timing']=[[ [k,round(t-min(input_times),1)] for k,t in events] for events in logs] if input_times else []
 status['warning']=any(re.search('conflict|merge|another tab|elsewhere|newer|out of date|overwrit|changed externally',p.locator('body').inner_text(),re.I) for p in [a,b])
 status['conflict_action']=any(p.get_by_role('button',name=re.compile(r'merge|recover|copy|keep both|save as|version|resolve',re.I)).count()>0 for p in [a,b])
 ctx=a.context
 for page in ctx.pages:page.close()
 reopened=tab()
 reopened.wait_for_timeout(450)
 text=value(edit(reopened))
 status['after_close']=[k in text for k in ['Verse 236','Bridge 574']]
 status['in_local_storage']=reopened.evaluate('''()=>['Verse 236','Bridge 574'].map(t=>Object.values(localStorage).some(s=>s.includes(t)))''')
 status['reachable']=list(status['after_close'])
 if not all(status['reachable']):
  btn=reopened.get_by_role('button',name=re.compile('recover|conflict|version|other copy|alternate|merge',re.I))
  selector=reopened.locator('select:visible').filter(has=reopened.locator('option',has_text=re.compile('conflict|recover|copy',re.I))).first
  if selector.count():
   candidate=next(o for o in selector.locator('option').all() if o.get_attribute('value') not in (None,'') and re.search('conflict|recover|copy',o.inner_text(),re.I))
   status['action']=candidate.inner_text()
   selector.select_option(candidate.get_attribute('value'))
   reopened.wait_for_timeout(450)
   more=value(edit(reopened))
   status['reachable']=[a or t in more for a,t in zip(status['reachable'],['Verse 236','Bridge 574'])]
  elif btn.count():
   status['action']=btn.first.inner_text()[:100]
   btn.first.click()
   reopened.wait_for_timeout(340)
   more=value(edit(reopened))
   status['reachable']=[a or t in more for a,t in zip(status['reachable'],['Verse 236','Bridge 574'])]
 return status
def competing(tab,r,w):
 if w!=1280:return
 for order in ['forward','reverse']:
  if order=='reverse':
   clean=tab()
   clean.evaluate('localStorage.clear()')
   for page in clean.context.pages:page.close()
  r[order]=simultaneous(tab,order=='reverse')
 r['success']=all(all(r[key]['reachable']) for key in ['forward','reverse'])
if __name__=='__main__':
 import sys
 for base in sys.argv[1:]:
  file=root/(base+'-actions.json')
  data=json.loads(file.read_text())
  first=root/(base+'-preselect.json')
  if not first.exists():first.write_bytes(file.read_bytes())
  with sync_playwright() as pw:
   b=pw.chromium.launch(channel='msedge')
   with application(b,out/(base+'.html'),1280) as (tab,errors):
    r={'errors':errors}
    competing(tab,r,1280)
    assert not errors
    print(base,r['success'],[(k,r[k]['reachable'],r[k].get('action')) for k in ('forward','reverse')])
    data['1280']['competing']=r
   b.close()
  file.write_text(json.dumps(data,indent=2))


