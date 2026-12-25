from workflow import *
from compare import app
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for n in cfg:
  if len(sys.argv)>1 and not any(k in n for k in sys.argv[1:]):continue
  p=b.new_page(viewport=dict(width=1280,height=860))
  p.set_default_timeout(3500)
  errors=[]
  p.on('pageerror',lambda e:errors.append(str(e)[-350:]))
  p.route('**/*',lambda r:r.fulfill(body='<main></main>',content_type='text/html') if r.request.url=='http://127.0.0.1/' else r.abort())
  p.goto('http://127.0.0.1/')
  p.set_content('<iframe style="position:fixed;inset:0;width:100%;height:100%" sandbox="allow-scripts allow-forms"></iframe>')
  try:
   p.evaluate('s=>{document.querySelector("iframe").srcdoc=s}',app(out/(n+'.html')).replace('__SAVED__','[]'))
   p.wait_for_timeout(820)
   z=p.frames[1]
   print(n,errors,len(z.locator('canvas').all()),flush=True)
   for k in ['note','chat']:
    if k=='chat' and 'closeEdit' in cfg[n] and loc(z,n,'closeEdit').is_visible():act(z,n,'closeEdit')
    if k+'Tab' in cfg[n]:act(z,n,k+'Tab')
    if k=='note' and 'edit' in cfg[n] and (not loc(z,n,k).is_visible() or loc(z,n,k).evaluate('e=>e.readOnly')):act(z,n,'edit')
    t=loc(z,n,k)
    t.click()
    t.press('Control+Home')
    p.keyboard.insert_text('Apple 864')
    p.wait_for_timeout(300)
    assert 'Apple 864' in value(t)
   if 'send' in cfg[n]:act(z,n,'send')
   else:p.keyboard.press('Enter')
   z.wait_for_timeout(600)
   print(value(loc(z,n,'chat')), loc(z,n,'log').inner_text()[-120:],z.locator('body').inner_text()[-150:])
   assert 'Apple 864' in loc(z,n,'log').inner_text()
   assert not value(loc(z,n,'chat'))
   print('fields ok' ,errors,flush=True)
  except Exception as e:print('FAIL',str(e)[-350:],errors[:3],flush=True)
  p.close()
 b.close()
