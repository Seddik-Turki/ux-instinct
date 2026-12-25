from preview import *
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in out.glob('*nudge.html'):
  p=b.new_page()
  p.on('pageerror',lambda e:print(str(e)[:110]))
  p.route('**/*',lambda route:route.fulfill(content_type='text/html',body='<iframe sandbox="allow-scripts" style="width:840px;height:680px"></iframe>'))
  p.goto('http://127.0.0.1/preview')
  p.locator('iframe').evaluate('(e,s)=>e.srcdoc=s',preview(f).replace('__SAVED__','[]'))
  p.wait_for_timeout(900)
  print(f.stem,[x.locator('textarea:visible,input:visible').count() for x in p.frames],flush=True)
  p.close()
 b.close()


