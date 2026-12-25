from exercise import *
def try_panel(p,j,w):
 name=p.evaluate('j=>records[index].id.split("-").slice(0,2).join("-")+"-"+records[index].id.split("-")[2+Number(j===sides[index])]',j)
 frame=p.locator('#panels>section>iframe').nth(j).content_frame
 r=dict(name=name,width=w)
 try:
  r['overflow']=frame.locator('html').evaluate('e=>e.scrollWidth>innerWidth+1')
  if cfg[name].get('start'):getloc(frame,'start',name).click()
  n,m=fields(frame,name)
  a=n.input_value(timeout=4200)
  write(p,n,marker)
  write(p,m,draft)
  r['typed']=values(frame,name)==[marker+a,draft]
  n.click()
  p.keyboard.press('Control+z')
  p.wait_for_timeout(440)
  r['notesFirst']=values(frame,name)==[a,draft]
  p.keyboard.press('Control+Shift+z')
  p.wait_for_timeout(1450)
  r['redo']=values(frame,name)==[marker+a,draft]
  m.evaluate("e=>e.dataset.testold='yes'")
  p.click('[data-reopen="'+('AB'[j])+'"]')
  p.wait_for_timeout(1100)
  if cfg[name].get('start'):getloc(frame,'start',name).click()
  r['fresh']=fields(frame,name)[1].get_attribute('data-testold') is None
  note,chat=values(frame,name)
  r['notes']=note==marker+a
  r['draft']=chat==draft
 except Exception as e:r['issue']=repr(e)[:190]
 print(r,flush=True)
 return r
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 rows=[]
 for w in [1280,390]:
  p=b.new_page(viewport=dict(width=w,height=860))
  p.set_default_timeout(5500)
  errors=[]
  p.on('pageerror',lambda e:errors.append(str(e)[:140]))
  assert p.goto('http://127.0.0.1:48731/121/'+sys.argv[1]).ok
  assert p.locator('#submitVote').is_disabled()
  assert p.locator('#trial option').count()==4
  for i in range(4):
   p.select_option('#trial',str(i))
   p.click('#design button:last-child')
   assert p.locator('#submitVote').is_enabled()
   p.click('summary')
   p.wait_for_timeout(600)
   for j,side in enumerate('AB'):
    if w==390:p.click('#solo'+side)
    else:p.click('#both')
    assert p.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
    rows.append(try_panel(p,j,w))
    Path('live'+sys.argv[1]+'.json').write_text(json.dumps(rows))
   p.click('#behavior button:last-child')
   p.click('#both')
  if errors:print(errors,flush=True)
  p.close()
 b.close()
