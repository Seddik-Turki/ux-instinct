from transfer import *
cfg.update({n.replace('-nudge','-prior'):d for n,d in read(root.parent/'research-226/selectors.json').items() if n.endswith('-nudge')})
def exercise(p,j,w):
 name=p.evaluate('j=>records[index].id.split("-").slice(0,2).join("-")+"-"+records[index].id.split("-")[2+Number(j===sides[index])]',j)
 fr=p.locator('#panels>section>iframe').nth(j).content_frame
 r=dict(name=name,width=w,steps=[])
 if name=='show1-astra-nudge':
  p.wait_for_timeout(510)
  r['unavailable']='Startup error'
  r['match']=fr.locator('body').inner_text().find('Foley')>=0 and fr.locator('#edit').count()==1 and fr.locator('iframe').count()==0
  return r
 def chat():
  return getloc(fr,'chat',name)
 def openit(key):
  for sel in cfg[name].get('beforeNav',[]):
   if fr.locator(sel).first.is_visible():
    fr.locator(sel).first.click()
    p.wait_for_timeout(360)
  getloc(fr,key,name).click()
  p.wait_for_timeout(510)
  for sel in cfg[name].get('drawers',[]):
   if fr.locator(sel).get_attribute('aria-expanded')=='false':
    fr.locator(sel).click()
    p.wait_for_timeout(340)
  for sel in cfg[name].get('afterNav',[]):
   if fr.locator(sel).first.is_visible():
    fr.locator(sel).first.click()
    p.wait_for_timeout(350)
  chat().wait_for(state='visible')
 def snap():r['steps'].append(chat().input_value())
 try:
  for k,value in [('home',first),('other',second)]:
   openit(k)
   chat().click()
   p.keyboard.insert_text(value)
  if 'visit' in sys.argv:
   p.wait_for_timeout(380)
   for k in ['home','other']:
    openit(k)
    chat().click()
    snap()
    for cmd in ['Control+z','Control+Shift+z']:
     p.keyboard.press(cmd)
     p.wait_for_timeout(340)
     snap()
   for k in ['home','other']:
    openit(k)
    chat().click()
    snap()
   r['match']=[sha(v.encode()) for v in r['steps']]==read(here/'revisit'/(name+'.chatkeys'))['values']
   return r
  p.wait_for_timeout(290)
  snap()
  for key in ['Control+z']*2+['Control+Shift+z']*2:
   p.keyboard.press(key)
   p.wait_for_timeout(280)
   snap()
  openit('home')
  snap()
  expect=['' if v[1]=='Original' else v[1] for v in read(here/(name+'.one.chatkeys'))['steps'][:6]]
  r['match']=expect==r['steps']
 except Exception as e:r['issue']=repr(e)[:160]
 return r
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 page=sys.argv[1]
 rows=[]
 for w in [1280,390]:
  p=b.new_page(viewport=dict(width=w,height=860))
  p.set_default_timeout(4900)
  assert p.goto('http://127.0.0.1:48731/232/'+page).ok
  for i in range(4):
   p.select_option('#trial',str(i))
   p.click('summary')
   for j,side in enumerate('AB'):
    p.click('#solo'+side)
    p.wait_for_timeout(620)
    r=exercise(p,j,w)
    rows.append(r)
    Path(('return' if 'visit' in sys.argv else 'check')+page+'.json').write_text(json.dumps(rows))
    print(w,r['name'],r.get('match'),r.get('issue'),flush=True)
   p.click('#both')
  p.close()
 b.close()
