from exercise import *
def trial(tab,name,r):
 p=tab()
 p.set_default_timeout(5000)
 p.wait_for_timeout(750)
 interact(p,'home',name)
 interact(p,'toggle',name)
 msg='Repeat 508'
 def draft():return fields(p,name)[1]
 def count():return getloc(p,'log',name).inner_text().count(msg)
 def send():return getloc(p,'send',name)
 def typeit():
  t=draft()
  t.click()
  t.press('Control+a')
  t.press('Backspace')
  p.keyboard.type(msg,delay=49)
  p.wait_for_timeout(650)
  assert draft().input_value()==msg
 typeit()
 send().click()
 p.wait_for_timeout(740)
 r['queued']=count()
 r['kept']=draft().input_value()
 typeit()
 r['enabled']=send().is_enabled()
 if r['enabled']:send().click()
 p.wait_for_timeout(710)
 r['again']=count()
 interact(p,'toggle',name)
 p.wait_for_timeout(1650)
 r['live']=count()
 p.close()
 p=tab()
 p.wait_for_timeout(860)
 interact(p,'home',name)
 r['opened']=count()
 r['pass']=r['enabled'] and r['live']==r['opened']==2
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for name in cfg:
  if sys.argv[1] not in name:continue
  f=out/(name+'.html')
  target=f.with_suffix('.again')
  if target.exists():continue
  with application(b,f,1280) as (tab,errors):
   r=dict(errors=errors,source=matches(f)['output'])
   try:trial(tab,name,r)
   except Exception as e:r['issue']=repr(e)[:160]
   target.write_text(json.dumps(r))
   print(name,r.get('pass'),r.get('issue'),flush=True)
 b.close()
