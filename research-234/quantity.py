from workflow import *
def examine(tab,name,r):
 def start():
  p=tab()
  p.set_default_timeout(6000)
  p.wait_for_timeout(830)
  interact(p,'home',name)
  return p
 def button(rx):
  return p.get_by_role('button',name=rx).first
 def data():
  return p.locator('input[type=number]:visible,input[inputmode=numeric]:visible,input[aria-label*="quantity" i]:visible').first
 def open_recipe():
  if not data().count() and p.locator('#editRecipe:visible').count():
   p.locator('#editRecipe').click()
   p.wait_for_timeout(470)
  if not data().count():
   for rx in [r'edit (?:stem )?recipe',r'edit (?:flowers|stems|ingredients)',r'^recipe']:
    b=button(re.compile(rx,re.I))
    if b.count() and b.is_visible():
     b.click()
     p.wait_for_timeout(480)
     break
  return data()
 def save():
  for rx in [r'^save (?:recipe|stems|changes)',r'^done$',r'^save$']:
   b=button(re.compile(rx,re.I))
   if b.count() and b.is_visible():
    if b.is_enabled():b.click()
    p.wait_for_timeout(380)
    break
 def current():return fields(p,name)[1].input_value()
 p=start()
 write(p,fields(p,name)[1],draft)
 assert current()==draft
 field=open_recipe()
 if not field.count():
  r['available']=False
  return
 r['available']=True
 r['target']=field.evaluate('e=>[e.type,e.getAttribute("aria-label"),e.step,e.min,e.max,e.value]')
 initial=float(field.input_value())
 field.click()
 p.keyboard.press('ArrowUp')
 p.wait_for_timeout(270)
 r['up']=field.input_value()
 r['focus']=field.evaluate('e=>e===document.activeElement')
 p.keyboard.press('ArrowDown')
 p.wait_for_timeout(270)
 r['down']=field.input_value()
 p.keyboard.press('ArrowUp')
 p.wait_for_timeout(300)
 save()
 r['after']=current()
 interact(p,'other',name)
 r['away']=current()
 interact(p,'home',name)
 r['returned']=current()
 p.close()
 p=start()
 r['reopened']=current()
 r['value']=open_recipe().input_value()
 r['chat']=all(r[k]==draft for k in ['after','returned','reopened']) and not r['away']
 r['arrows']=r['focus'] and float(r['up'])==initial+1 and float(r['down'])==initial
 r['saved']=float(r['value'])==initial+1
 r['pass']=r['arrows'] and r['chat'] and r['saved']
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for name in cfg:
  if len(sys.argv)>1 and sys.argv[1] not in name:continue
  f=out/(name+'.html')
  dest=f.with_suffix('.quantity')
  if dest.exists():continue
  with application(b,f,1280) as (tab,errors):
   r=dict(source=matches(f)['output'],errors=errors)
   try:examine(tab,name,r)
   except Exception as e:r['issue']=repr(e)[:210]
   dest.write_text(json.dumps(r))
   print(name,r.get('target'),r.get('pass'),r.get('issue'),flush=True)
 b.close()
