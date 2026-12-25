from visibility import *
with sync_playwright() as pw:
 b=launch(pw,1)
 for kind in ['link','minimize','target','link2']:
  ctx=b.new_context(offline=True)
  a=ctx.new_page();a.set_content('<input><a href="about:blank" target="_blank">test</a>')
  client=ctx.new_cdp_session(a)
  if kind.startswith('link'):
   with ctx.expect_page() as e:a.click('a')
   z=e.value
  elif kind=='target':
   with ctx.expect_page() as e:client.send('Target.createTarget',{'url':'about:blank','newWindow':False,'background':False,'browserContextId':client.send('Target.getTargetInfo')['targetInfo']['browserContextId']})
   z=e.value
  else:z=ctx.new_page()
  switch(a,z)
  win=client.send('Browser.getWindowForTarget')['windowId']
  print(kind,win,ctx.new_cdp_session(z).send('Browser.getWindowForTarget')['windowId'])
  a.click('input');a.mouse.down()
  if kind=='minimize':client.send('Browser.setWindowBounds',{'windowId':win,'bounds':{'windowState':'minimized'}})
  elif kind=='link2':ctx.new_cdp_session(z).send('Page.bringToFront')
  else:z.bring_to_front()
  z.wait_for_timeout(450);print(a.evaluate('[document.visibilityState,document.hasFocus()]'))
  if kind=='minimize':client.send('Browser.setWindowBounds',{'windowId':win,'bounds':{'windowState':'normal'}})
  a.bring_to_front();a.mouse.up();print(a.evaluate('window.__observed.slice(3)'))
  ctx.close()
 b.close()
