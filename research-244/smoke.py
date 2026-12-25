from preview import *
from exercise import *
import json
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for name in cfg:
  dest=out/(name+'.preview')
  if dest.exists():continue
  f=out/(name+'.html')
  r=dict(source=matches(f)['output'],errors=[])
  p=b.new_page(viewport=dict(width=1300,height=900))
  p.set_default_timeout(5400)
  p.on('pageerror',lambda e:r['errors'].append(str(e)[:130]))
  url='http://127.0.0.1:48731/fixture'
  p.route('**/*',lambda route:route.fulfill(body='<iframe style="width:1280px;height:860px" sandbox="allow-scripts allow-forms"></iframe>',content_type='text/html') if route.request.url==url else route.abort())
  import html
  try:
   p.goto(url,timeout=22000)
   code=preview(f).replace('__SAVED__','[]')
   p.evaluate("html=>{document.querySelector('iframe').srcdoc=html}",code)
   fr=p.locator('iframe').content_frame
   p.wait_for_timeout(1140)
   def nav(key):
    getloc(fr,key,name).click()
    p.wait_for_timeout(570)
    if cfg[name].get('chatTab'):getloc(fr,'chatTab',name).click()
   nav('home')
   t=fields(fr,name)[1]
   write(p,t,draft)
   r['typed']=t.input_value()
   assert r['typed']==draft
   nav('other')
   r['away']=fields(fr,name)[1].input_value()
   nav('home')
   t=fields(fr,name)[1]
   r['back']=t.input_value()
   if not r['back']:write(p,t,draft)
   getloc(fr,'send',name).click()
   p.wait_for_timeout(730)
   r['sent']=getloc(fr,'log',name).inner_text().count(draft)
  except Exception as e:r['issue']=repr(e)[:190]
  dest.write_text(json.dumps(r))
  print(name,r,flush=True)
  p.close()
 b.close()
