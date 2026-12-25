from preview import *
from workflow import *
n=sys.argv[1]
src=preview(out/(n+'.html')).replace('__SAVED__','[]')
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 p=b.new_page(viewport=dict(width=1280,height=860))
 p.set_default_timeout(4600)
 errors=[]
 p.on('pageerror',lambda e:errors.append(str(e)[:115]))
 p.route('**/*',lambda r:r.fulfill(content_type='text/html',body='<html></html>'))
 p.goto('http://127.0.0.1/')
 p.set_content('<iframe style="width:100%;height:800px" sandbox="allow-scripts allow-forms"></iframe>')
 p.locator('iframe').evaluate('(e,s)=>e.srcdoc=s',src)
 p.wait_for_timeout(1250)
 fr=p.locator('iframe').first.content_frame
 print(errors,flush=True)
 box=loc(fr,n,'chat')
 box.click()
 p.keyboard.insert_text('Pine 826')
 p.wait_for_timeout(490)
 print('typed',value(box),errors,flush=True)
 loc(fr,n,'send').click()
 p.wait_for_timeout(1400)
 print('sent',loc(fr,n,'log').inner_text().count('Pine 826'),value(box),errors,flush=True)
 assert loc(fr,n,'log').inner_text().count('Pine 826')==1 and not value(box) and not errors
 b.close()
