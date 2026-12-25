from probe import *
from compare import app
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for n in cfg:
  if sys.argv[1:] and n not in sys.argv[1:]:continue
  with application(b,out/(n+'.html'),1280) as (tab,errors):
   p=tab();p.route('https://review.invalid/',lambda r:r.fulfill(body='<html></html>',content_type='text/html'));p.goto('https://review.invalid/')
   p.set_content('<style>*{margin:0}</style><iframe width="1260" height="820" sandbox="allow-scripts allow-forms"></iframe>')
   src=app(out/(n+'.html')).replace('__SAVED__','[]')
   p.locator('iframe').evaluate('(e,v)=>e.srcdoc=v',src);p.wait_for_timeout(700)
   z=p.locator('iframe').element_handle().content_frame()
   try:
    if cfg[n].get('single'):readall(z,n)
    for k in fields:
     t=show(z,n,k);t.click();t.press('Control+Home');p.keyboard.insert_text('Ready 885. ')
    p.wait_for_timeout(500)
    assert all('Ready 885.' in s for s in readall(z,n)),[v[:14] for v in readall(z,n)]
    locate(z,n,'send').click();p.wait_for_timeout(550)
    assert 'Ready 885.' in locate(z,n,'log').inner_text() and not val(locate(z,n,'chat')).strip(),('send',val(locate(z,n,'chat')))
    print(n,'ok',errors,flush=True)
   except Exception as e:print(n,'FAIL',str(e)[:115],errors,flush=True)
 b.close()



