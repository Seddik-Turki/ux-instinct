from playwright.sync_api import sync_playwright
import time
with sync_playwright() as pw:
 for extra in [{},dict(ignore_default_args=['--disable-backgrounding-occluded-windows','--disable-renderer-backgrounding','--disable-background-timer-throttling','--disable-back-forward-cache'])]:
  b=pw.chromium.launch(channel='msedge',**extra)
  ctx=b.new_context(offline=True)
  ctx.route('**/*',lambda r:r.fulfill(body='<title>Test</title>',content_type='text/html'))
  a=ctx.new_page()
  a.goto('https://trial.invalid/')
  a.evaluate("()=>{window.life=[];for(let k of ['freeze','resume','visibilitychange','pagehide','pageshow'])document.addEventListener(k,e=>life.push([k,e.isTrusted,document.visibilityState]))}")
  s=ctx.new_cdp_session(a)
  print(a.evaluate('document.visibilityState'))
  t=ctx.new_page()
  t.goto('https://trial.invalid/b')
  t.bring_to_front()
  print(a.evaluate('document.visibilityState'))
  for op in ['normal','minimize','back']:
   if op=='back':
    a.goto('https://trial.invalid/away')
    t.wait_for_timeout(400)
    a.go_back(wait_until='commit',timeout=5000)
   else:
    if op=='minimize':
     win=s.send('Browser.getWindowForTarget')
     s.send('Browser.setWindowBounds',dict(windowId=win['windowId'],bounds=dict(windowState='minimized')))
     t.wait_for_timeout(360)
    s.send('Page.setWebLifecycleState',dict(state='frozen'))
    t.wait_for_timeout(420)
    s.send('Page.setWebLifecycleState',dict(state='active'))
   a.wait_for_timeout(350)
   print(op,a.evaluate('[document.visibilityState,window.life]'),flush=True)
  b.close()
