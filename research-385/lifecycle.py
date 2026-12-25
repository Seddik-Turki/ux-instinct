from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for mode in [True,False]:
  ctx=b.new_context(offline=True)
  a=ctx.new_page();z=ctx.new_page()
  for p in [a,z]:
   p.set_content('<input id="a">')
   s=ctx.new_cdp_session(p);s.send('Emulation.setFocusEmulationEnabled',dict(enabled=mode))
  a.bring_to_front();a.click('input')
  a.evaluate("""()=>{window.events=[];for(let k of ['blur','focus','visibilitychange','pointerdown','pointerup'])window.addEventListener(k,e=>events.push([k,e.isTrusted,document.hidden,document.hasFocus()]),true)}""")
  a.mouse.down();z.bring_to_front();z.wait_for_timeout(500)
  c=ctx.new_cdp_session(a);c.send('Page.setWebLifecycleState',dict(state='frozen'));z.wait_for_timeout(250);c.send('Page.setWebLifecycleState',dict(state='active'))
  print(mode,a.evaluate('[document.hasFocus(),document.hidden]'))
  a.bring_to_front();a.mouse.up()
  print(a.evaluate('events'))
  ctx.close()
 b.close()

