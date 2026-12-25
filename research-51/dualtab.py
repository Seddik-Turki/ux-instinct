"""Competing translations. Use only visible app controls to score recovery."""
from probe import *
markers=['Brook 312','River 873']
def flags(t):return [m in t for m in markers]
def primary(p):return p.locator('textarea:visible').first.input_value()
def visible(p):
 return '\n'.join([p.locator('body').inner_text(),*p.locator('textarea:visible').evaluate_all('els=>els.map(e=>e.value)')])
def inspect(p):
 event=[]
 for i in range(3):
  if all(flags(visible(p))):break
  sel=p.locator('select:visible').filter(has=p.locator('option',has_text=re.compile('conflict|recover|alternate|cop(y|ies)|other version',re.I))).first
  if sel.count():
   choices=[o for o in sel.locator('option').all() if re.search('conflict|recover|alternate|cop(y|ies)|other version',o.inner_text(),re.I)]
   opt=next((o for o in choices if not o.is_disabled() and o.get_attribute('value')!=''),None)
   if opt is None:break
   event.append(opt.inner_text())
   sel.select_option(label=event[-1])
   break
  controls=p.locator('button:visible,summary:visible,a:visible,[role=button]:visible')
  options=[]
  for x in controls.all():
   label=x.evaluate("e=>[e.innerText,e.title,e.getAttribute('aria-label')].filter(Boolean).join(' ').trim()")
   if re.search(r'conflict|recover|alternate|cop(y|ies)|versions?|history|preview|compare|view draft',label,re.I) and not re.search('restore|replace|discard|delete|overwrite|use this',label,re.I) and label not in event and x.is_enabled():options.append((x,label))
  if not options:break
  x,label=options[0]
  event.append(label)
  x.click()
  p.locator('body').evaluate('e=>new Promise(r=>setTimeout(r,270))')
  if flags(visible(p))!=flags(primary(p)):break
 return event
def compete(tab,reverse):
 pages=[tab(),tab()]
 for p in pages:
  e=p.locator('textarea:visible').first
  e.focus()
  pos=e.input_value().find('the willow')
  assert pos>=0
  e.evaluate('(e,pos)=>e.setSelectionRange(pos,pos+10)',pos)
  p.evaluate("""()=>{window.times=[];let now=()=>performance.timeOrigin+performance.now();
  document.addEventListener('input',()=>times.push(['input',now()]),true);
  const save=Storage.prototype.setItem;
  Storage.prototype.setItem=function(k,v){let result=save.apply(this,arguments);if(this===localStorage&&/Brook 312|River 873/.test(v))times.push(['write',now()]);return result}}""")
 for i in ([1,0] if reverse else [0,1]):pages[i].keyboard.insert_text(markers[i])
 pages[0].wait_for_timeout(2500)
 times=[e for p in pages for e in p.evaluate('times')]
 inputs=[v for k,v in times if k=='input']
 writes=[v for k,v in times if k=='write']
 assert len(inputs)==2,inputs
 for p in pages:p.close()
 p=tab()
 pairs=p.evaluate('Object.entries(localStorage)')
 initial=primary(p)
 events=inspect(p)
 p.wait_for_timeout(1400)
 seen=flags(visible(p))
 p.close()
 later=tab()
 current=primary(later)
 later.close()
 found=[x or y for x,y in zip(flags(initial),seen)]
 return dict(overlap=bool(writes and max(inputs)<min(writes)),writes=len(writes),stored=flags(str(pairs)),initial=flags(initial),events=events,seen=seen,found=found,unchanged=current==initial,success=all(found) and current==initial,storage=pairs)
def competing(tab,r,w):
 if w!=1280:return
 for order in ['forward','reverse']:
  if order=='reverse':
   p=tab()
   p.evaluate('localStorage.clear()')
   p.close()
  result=compete(tab,order=='reverse')
  r[order]=result
 r['success']=all(r[o]['success'] for o in ['forward','reverse'])

