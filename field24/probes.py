import re,hashlib
def probe(p,app,picker=False):
 p.set_default_timeout(4000)
 findings={}
 def check(name,fn):
  try:
   signal,proof=fn()
   findings[name]=dict(signal=signal,proof=proof)
  except Exception as ex:findings[name]=dict(signal=None,proof=str(ex)[:300])
 def body():return ' '.join(p.locator('body').inner_text().split())
 def by(rx):return p.get_by_role('button',name=re.compile(rx,re.I))
 def reload():
  p.evaluate('localStorage.clear();sessionStorage.clear()');p.reload();p.wait_for_timeout(150)
 if app in ['Accord','Strata','Cadence']:
  groups={'Accord':['compensation','access rights','shared assets'],'Strata':['specimen','interpretation','laboratory|lab evidence|lab results|evidence'],'Cadence':['harmony','lyrics','recording']}[app]
  def area():
   q=p.locator('textarea:visible,[contenteditable=true]:visible')
   return q.last if q.count() else p.locator('input[type=text]:visible,input:not([type]):visible').last
  def value():return area().evaluate('x=>x.value??x.innerText')
  def switch(rx):
   for sel in p.locator('select:visible').all():
    for o in sel.locator('option').all():
     if re.search(rx,o.inner_text(),re.I):sel.select_option(value=o.evaluate('x=>x.value'));p.wait_for_timeout(110);return
   candidates=p.locator('button:visible,a:visible,[role=tab]:visible,[role=button]:visible,nav li:visible,aside li:visible').filter(has_text=re.compile(rx,re.I))
   if candidates.count():candidates.first.click()
   elif rx=='specimen' and by('Basalt').count():by('Basalt').first.click()
   else:p.get_by_text(re.compile('^(?:'+rx+')',re.I)).first.click()
   p.wait_for_timeout(110)
  def draft():
   switch(groups[0]);area().fill('Aster draft')
   switch(groups[1]);first=value();area().fill('Raven draft')
   switch(groups[0]);one=value()
   switch(groups[1]);two=value()
   return first=='' and one=='Aster draft' and two=='Raven draft',[first,one,two]
  if not picker:check('draft',draft)
  def keys():
   reload();q=area();q.fill('North');q.press('End');q.press('Shift+Enter');q.press_sequentially('bank')
   newline=value()
   q.evaluate("""x=>x.dispatchEvent(new KeyboardEvent('keydown',{key:'Enter',code:'Enter',isComposing:true,keyCode:229,bubbles:true,cancelable:true}))""")
   composing=value()
   if composing:q.press('Enter')
   p.wait_for_timeout(250)
   sent=body().count('North bank')
   return newline=='North\nbank' and composing==newline and not value() and sent==1,[newline,composing,value(),sent]
  if not picker:check('send',keys)
  def files():
   reload();switch(groups[0]);area().fill('Note with attachment')
   inp=p.locator('input[type=file]')
   if not inp.count():return False,'No file input in initial composer'
   accepts=inp.first.get_attribute('accept') or ''
   typ='application/pdf' if app!='Strata' and (not accepts or 'pdf' in accepts) else 'image/png'
   name='Sample17.'+typ.split('/')[1]
   import base64
   data=b'%PDF-1.4\n%%EOF' if typ=='application/pdf' else base64.b64decode('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mNk+A8AAQUBAScY42YAAAAASUVORK5CYII=')
   payload=dict(name=name,mimeType=typ,buffer=data)
   trigger=p.locator('button#attach:visible').or_(by('^attach|choose file|browse files|add files|upload file|^pick file'))
   path='native input'
   if trigger.count():
    try:
     with p.expect_file_chooser(timeout=1300) as fc:trigger.first.click()
     fc.value.set_files(payload)
     path='visible picker'
    except Exception:
     inp.first.set_input_files(payload)
     path='native input fallback'
   else:inp.first.set_input_files(payload)
   p.wait_for_timeout(140)
   if p.locator('dialog[open]').count() and by('^Done$').count():by('^Done$').first.click()
   def contains():return name in body() or p.locator('input[type=file]').evaluate_all("els=>els.some(e=>e.files.length&&e.files[0].name.startsWith('Sample17'))")
   start=contains();switch(groups[1]);other=contains();switch(groups[0]);again=contains()
   return start and not other and again and value()=='Note with attachment',dict(path=path,start=start,other=other,returned=again,text=value())
  check('attachment',files)
  def mobile():
   reload();p.set_viewport_size({'width':375,'height':320});q=area();q.fill('Mobile message');p.wait_for_timeout(220)
   send=by('send|post message')
   if not send.count():send=p.locator('button[type=submit]:visible')
   def reachable(x):return x.evaluate("""e=>{let b=e.getBoundingClientRect(),x=b.left+b.width/2,y=b.top+b.height/2;return [b.left,b.top,b.width,b.height,e.contains(document.elementFromPoint(x,y))]}""")
   r=[reachable(q),reachable(send.last)]
   return all(x[-1] for x in r),r
  if not picker:check('short',mobile)
 elif app in ['Mortise','Vessel','Orbital']:
  def canvas():
   els=p.locator('canvas:visible,svg:visible').all()
   if not els:raise ValueError('Missing canvas or SVG')
   return max(els,key=lambda x:x.evaluate('x=>x.clientWidth*x.clientHeight'))
  def center():
   a=canvas().bounding_box();return int(a['x']+a['width']/2),int(a['y']+a['height']/2)
  def active():return p.evaluate('!!document.fullscreenElement')
  def fullscreen():
   x,y=center();p.mouse.click(x,y);p.keyboard.press('f');p.wait_for_timeout(390);on=active()
   p.keyboard.press('f');p.wait_for_timeout(380);off=not active()
   if active():p.evaluate('document.exitFullscreen()')
   return on and off,dict(entered=on,exited=off)
  check('fullscreen',fullscreen)
  def button():
   reload();loc=by('full.?screen|expand view|enter presentation|⛶')
   if not loc.count():loc=p.locator('button[title*="full" i]:visible')
   if not loc.count():return False,'No matching button'
   label=loc.first.evaluate("e=>e.innerText||e.title||e.getAttribute('aria-label')")
   loc.first.click();p.wait_for_timeout(430);ok=active()
   if ok:p.evaluate('document.exitFullscreen()')
   return ok,label
  check('button',button)
  def cancel():
   reload();el=canvas();x,y=center()
   def frame():
    p.wait_for_timeout(120)
    return hashlib.sha256(el.screenshot(timeout=3100,animations='disabled')).hexdigest()[:12]
   p.mouse.move(x,y);start=frame()
   p.evaluate("""()=>document.addEventListener('pointerdown',e=>window.__lastProbePointer=[e.target,e.pointerId],{once:true,capture:true})""")
   p.mouse.down();p.mouse.move(x+26,y+14,steps=4)
   p.evaluate("""()=>{let [el,id]=window.__lastProbePointer;el.dispatchEvent(new PointerEvent('pointercancel',{pointerId:id,pointerType:'mouse',bubbles:true}))}""")
   moved=frame();still=frame();p.mouse.move(x+65,y-5,steps=4);after=frame()
   p.mouse.up();p.mouse.move(x,y);p.mouse.down();p.mouse.move(x-37,y+8,steps=4);p.mouse.up();again=frame()
   proof=[start,moved,still,after,again]
   if moved!=still or start==moved:return None,proof
   return after==moved and again!=after,proof
  check('cancel',cancel)
  def reset():
   reload();el=canvas();x,y=center()
   loc=by('reset (?:view|camera|orbit|position)|home view|original view|default view|restore view|^reset$|^home$')
   if not loc.count():return False,'No matching camera reset control'
   def snap():
    p.mouse.move(2,2);p.wait_for_timeout(410)
    return hashlib.sha256(el.screenshot(timeout=3000,animations='disabled')).hexdigest()[:12]
   original=snap();p.mouse.move(x,y);p.mouse.down();p.mouse.move(x+53,y+12,steps=4);p.mouse.up();moved=snap()
   loc.first.click();p.wait_for_timeout(410);final=snap()
   return original==final and moved!=original,[original,moved,final]
  check('reset',reset)
 else:
  def change():
   nums=p.locator('input[type=number]:visible')
   if not nums.count():return None,'No numeric inputs at startup'
   q=nums.first;a=body();v=q.input_value();q.fill('');q.press('Tab');p.wait_for_timeout(120);blank=body()
   q.fill('18' if app=='Portion' else '33000');q.press('Tab');p.wait_for_timeout(200)
   b=body();return b!=a and not re.search(r'NaN|Infinity',blank+b),[v,blank[:130],b[:200]]
  check('numeric',change)
 return findings


