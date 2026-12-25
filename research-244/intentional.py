from exercise import *
def run(tab,name,r):
 def start():
  p=tab()
  p.set_default_timeout(6000)
  p.wait_for_timeout(820)
  interact(p,'home',name)
  return p
 def snapshot(key):
  text=fields(p,name)[1].input_value()
  log=getloc(p,'log',name).inner_text()
  r[key]=[text,log.count(draft),'Private 903' in log]
 def net():
  return getloc(p,'toggle',name).evaluate("e=>[e.innerText,e.title,e.getAttribute('aria-label'),e.getAttribute('aria-checked'),e.getAttribute('aria-pressed'),e.matches('input')?e.checked:e.querySelector('input')?.checked]")
 p=start()
 on=net()
 interact(p,'toggle',name)
 assert on!=net()
 for k in ['once','twice']:
  field=fields(p,name)[1]
  field.fill('')
  write(p,field,draft)
  assert field.input_value()==draft
  getloc(p,'send',name).click()
  p.wait_for_timeout(440)
  snapshot(k)
 field=fields(p,name)[1]
 field.fill('')
 write(p,field,'Private 903')
 for k in ['online','again']:
  if k=='again':interact(p,'toggle',name)
  interact(p,'toggle',name)
  p.wait_for_timeout(1700)
  assert on==net()
  snapshot(k)
 p.close()
 p=start()
 snapshot('reopen')
 r['cleared']=all(r[k][0]=='' for k in ['once','twice'])
 r['pass']=all(r[k]==['Private 903',2,False] for k in ['online','again','reopen'])
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for name in cfg:
  if len(sys.argv)>1 and sys.argv[1] not in name:continue
  f=out/(name+'.html')
  dst=f.with_suffix('.intentional')
  if dst.exists():continue
  with application(b,f,1280) as (tab,errors):
   r=dict(source=matches(f)['output'],errors=errors)
   try:run(tab,name,r)
   except Exception as e:r['issue']=repr(e)[:180]
   dst.write_text(json.dumps(r))
   print(name,r.get('cleared'),r.get('pass'),r.get('issue'),flush=True)
 b.close()
