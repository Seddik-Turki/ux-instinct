from preview import *
from exercise import *
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for name in cfg:
  if not (out/(name+'.online')).exists():continue
  f=out/(name+'.html')
  dest=f.with_suffix('.previewSend')
  if dest.exists():continue
  matches(f)
  p=b.new_page()
  p.set_default_timeout(5000)
  r=dict(errors=[])
  p.on('pageerror',lambda e:r['errors'].append(str(e)[:140]))
  p.route('**/*',lambda route:route.fulfill(content_type='text/html',body='<iframe sandbox="allow-scripts allow-forms" style="width:840px;height:680px"></iframe>'))
  p.goto('http://127.0.0.1/preview')
  try:
   p.locator('iframe').evaluate('(e,s)=>e.srcdoc=s',preview(f).replace('__SAVED__','[]'))
   p.wait_for_timeout(1100)
   fr=p.locator('iframe').content_frame
   for sel in cfg[name].get('drawers',[]):
    if fr.locator(sel).get_attribute('aria-expanded')=='false':fr.locator(sel).click()
   if cfg[name].get('chatTab'):getloc(fr,'chatTab',name).click()
   for sel in ['#tabChat','[data-panel=chat]']:
    if fr.locator(sel).is_visible():fr.locator(sel).click()
   t=fields(fr,name)[1]
   write(p,t,draft)
   getloc(fr,'send',name).click()
   p.wait_for_timeout(400)
   p.keyboard.type('Iris 174',delay=55)
   p.wait_for_timeout(800)
   r['after']=t.input_value()
   r['count']=getloc(fr,'log',name).inner_text().count(draft)
   orig=read(f.with_suffix('.online'))
   r['matches']=r['after']==orig['afterKeys'] and r['count']==orig['count']
  except Exception as e:r['issue']=repr(e)[:160]
  print(name,r,flush=True)
  dest.write_text(json.dumps(r))
  p.close()
 b.close()

