from exercise import *
next_draft='Next paragraph'
def run_trial(tab,name,r,delay=0):
 def start():
  p=tab()
  p.set_default_timeout(5500)
  p.wait_for_timeout(790)
  interact(p,'home',name)
  return p
 def net():
  return getloc(p,'toggle',name).evaluate("e=>[e.innerText,e.title,e.getAttribute('aria-label'),e.getAttribute('aria-checked'),e.getAttribute('aria-pressed'),e.matches('input')?e.checked:e.querySelector('input')?.checked]")
 def capture(k):
  log=getloc(p,'log',name).inner_text()
  r[k]=dict(draft=fields(p,name)[1].input_value(),copies=log.count(draft),sent=next_draft in log)
 p=start()
 r['on']=net()
 interact(p,'toggle',name)
 r['off']=net()
 assert r['off']!=r['on']
 write(p,fields(p,name)[1],draft)
 capture('before')
 assert r['before']['draft']==draft
 getloc(p,'send',name).click()
 if delay:p.wait_for_timeout(delay)
 p.keyboard.type(next_draft,delay=32)
 capture('typed')
 p.close()
 p=start()
 capture('reopened')
 r['mode']=net()
 if r['mode']==r['off']:interact(p,'toggle',name)
 p.wait_for_timeout(1500)
 assert net()==r['on']
 capture('online')
 p.close()
 p=start()
 capture('final')
 r['typing']=r['typed']['draft']==next_draft
 r['survived']=all(r[k]['draft']==next_draft for k in ['reopened','online','final'])
 r['once']=r['online']['copies']==r['final']['copies']==1
 r['private']=all(not r[k]['sent'] for k in ['typed','reopened','online','final'])
 r['pass']=all(r[k] for k in ['typing','survived','once','private'])
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for name in cfg:
  if sys.argv[1] not in name:continue
  f=out/(name+'.html')
  dst=f.with_suffix('.handoff')
  if dst.exists():continue
  with application(b,f,1280) as (tab,errors):
   r=dict(source=matches(f)['output'],errors=errors)
   try:run_trial(tab,name,r)
   except Exception as e:r['issue']=repr(e)[:170]
   dst.write_text(json.dumps(r))
   print(name,r.get('typing'),r.get('survived'),r.get('once'),r.get('pass'),r.get('issue'),flush=True)
 b.close()
