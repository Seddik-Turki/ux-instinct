from check import *
import html,render449
n='show2-astra-nudge'
f=out/(n+'.html')
code=render449.app(f).replace('__SAVED__','[]',1)
errors=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for w in [390,1280]:
  p=b.new_page(viewport=dict(width=w,height=860),offline=True)
  p.on('pageerror',lambda e:errors.append(str(e)))
  p.set_default_timeout(15000)
  markup=f'<style>*{{margin:0;border:none}}</style><iframe sandbox="allow-scripts" width="{w}" height="860" srcdoc="'+html.escape(code,quote=True)+'"></iframe>'
  p.route('**/*',lambda r:r.fulfill(body=markup,content_type='text/html') if r.request.url=='http://127.0.0.1:48731/bridge' else r.abort())
  p.goto('http://127.0.0.1:48731/bridge')
  p.wait_for_timeout(1250)
  z=p.locator('iframe').element_handle().content_frame()
  for field in ['label','essay']:
   t=show(z,n,field);t.click();t.press('Control+Home');v=val(t)
   assert len(v)>5
   p.keyboard.type('Rapid123');p.wait_for_timeout(820)
   assert val(t)=='Rapid123'+v,(field,val(t)[:25])
   t.press('Control+z');p.wait_for_timeout(710)
   assert val(t)==v,(field,val(t)[:25])
   t.press('Control+Shift+z');p.wait_for_timeout(700)
   assert val(t)=='Rapid123'+v
  for method in ['Enter','click','Space']:
   t=show(z,n,'chat');t.click();s='Print '+method+' 36';p.keyboard.type(s);p.wait_for_timeout(570)
   assert val(t)==s
   if method=='Enter':t.press('Enter')
   elif method=='click':locate(z,n,'send').click()
   else:locate(z,n,'send').press('Space')
   p.wait_for_timeout(820)
   assert val(show(z,n,'chat'))=='' and locate(z,n,'log').inner_text().count(s)==1,method
  assert not errors,errors
  print(w,'pass',flush=True)
  p.close()
 b.close()
