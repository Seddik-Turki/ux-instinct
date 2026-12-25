import sys

from exercise import *
def try_panel(p,j,w):
 name=p.evaluate('j=>records[index].id.split("-").slice(0,2).join("-")+"-"+records[index].id.split("-")[2+Number(j===sides[index])]',j)
 frame=p.locator('#panels>section>iframe').nth(j).content_frame
 r=dict(name=name,width=w)
 if cfg[name].get('startupError'):
  r['startupError']=True
  return r
 try:
  r['overflow']=frame.locator('html').evaluate('e=>e.scrollWidth>innerWidth+1')
  n,m=fields(frame,name)
  if name=='show2-astra-nudge':
   n=frame.locator('#essay .isolated-editor textarea').first
   m=frame.locator('#chat .isolated-editor textarea').first
  if name=='show1-astra-prior':
   n=frame.locator('.essay-frame:visible textarea').first
   m=frame.locator('.message-frame:visible textarea').first
  def switch(id):
   btn=frame.locator(id)
   if btn.is_visible():btn.click()
  if cfg[name].get('panes'):
   for kind in ('care','chat'):
    frame.locator('[data-open='+kind+']').first.click()
    p.wait_for_timeout(420)
  for sel in cfg[name].get('drawers',[]):
   if frame.locator(sel).get_attribute('aria-expanded')=='false':switch(sel)
  if cfg[name].get('mobileChat'):
   frame.locator('#mobileChat').wait_for(state='attached')
   p.wait_for_timeout(450)
   switch('#mobileChat')
  switch(cfg[name].get('chatTab','#chatTab'))
  switch('[data-panel=chat]');switch('#tabChat')
  p.wait_for_timeout(390)
  write(p,m,draft)
  if cfg[name].get('mobileChat'):switch('#closeChat')
  if name=='show1-astra-prior':switch('#programmeTab')
  switch(cfg[name].get('scriptTab','#notesTab'))
  p.wait_for_timeout(350)
  if 'edit' in cfg[name]:getloc(frame,'edit',name).click()
  a=n.input_value(timeout=4200)
  write(p,n,marker)
  r['typed']=n.input_value()==marker+a
  p.keyboard.press('Control+z')
  p.wait_for_timeout(340)
  r['methodFirst']=n.input_value()==a
  p.keyboard.press('Control+Shift+z')
  p.wait_for_timeout(360)
  r['redo']=n.input_value()==marker+a
  if 'save' in cfg[name]:getloc(frame,'save',name).click()
  else:n.press('Tab')
  p.wait_for_timeout(1250)
  if cfg[name].get('mobileChat'):
   frame.locator('#mobileChat').wait_for(state='attached')
   p.wait_for_timeout(450)
   switch('#mobileChat')
  switch(cfg[name].get('chatTab','#chatTab'))
  switch('[data-panel=chat]');switch('#tabChat')
  p.wait_for_timeout(410)
  r['kept']=m.input_value()==draft
  m.evaluate("e=>e.dataset.testold='yes'")
  p.click('[data-reopen="'+('AB'[j])+'"]')
  p.wait_for_timeout(1040)
  if cfg[name].get('panes'):
   for kind in ('care','chat'):
    frame.locator('[data-open='+kind+']').first.click()
    p.wait_for_timeout(420)
  for sel in cfg[name].get('drawers',[]):
   if frame.locator(sel).get_attribute('aria-expanded')=='false':switch(sel)
  if cfg[name].get('mobileChat'):
   frame.locator('#mobileChat').wait_for(state='attached')
   p.wait_for_timeout(450)
   switch('#mobileChat')
  switch(cfg[name].get('chatTab','#chatTab'))
  switch('[data-panel=chat]');switch('#tabChat')
  p.wait_for_timeout(390)
  r['fresh']=m.get_attribute('data-testold') is None
  r['draft']=m.input_value()==draft
  if cfg[name].get('mobileChat'):switch('#closeChat')
  if name=='show1-astra-prior':switch('#programmeTab')
  switch(cfg[name].get('scriptTab','#notesTab'))
  p.wait_for_timeout(350)
  if 'edit' in cfg[name]:getloc(frame,'edit',name).click()
  r['method']=marker.strip() in n.input_value(timeout=3000)
 except Exception as e:r['issue']=repr(e)[:850]
 print(r,flush=True)
 return r
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 rows=read(Path('live'+sys.argv[1]+'.initial'))
 for w in [1280,390]:
  p=b.new_page(viewport=dict(width=w,height=860))
  p.set_default_timeout(5500)
  errors=[]
  p.on('pageerror',lambda e:errors.append(str(e)[:140]))
  assert p.goto('http://127.0.0.1:48731/189/'+sys.argv[1]).ok
  assert p.locator('#submitVote').is_disabled()
  assert p.locator('#trial option').count()==4
  for i in [2]:
   p.select_option('#trial',str(i))
   p.click('#design button:last-child')
   assert p.locator('#submitVote').is_enabled()
   p.click('summary')
   p.wait_for_timeout(600)
   for j,side in enumerate('AB'):
    if w==390:p.click('#solo'+side)
    else:p.click('#both')
    assert p.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
    r=try_panel(p,j,w)
    k=next(i for i,x in enumerate(rows) if x['name']==r['name'] and x['width']==w)
    rows[k]=r
    Path('live'+sys.argv[1]+'.json').write_text(json.dumps(rows))
   p.click('#behavior button:last-child')
   p.click('#both')
  assert not errors,errors[:2]
  p.close()
 b.close()






