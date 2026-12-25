from playwright.sync_api import sync_playwright
import json,tempfile
def launch(pw,mode):
 args=dict(channel='msedge',headless=True)
 if mode%2:args['ignore_default_args']=['--disable-backgrounding-occluded-windows','--disable-renderer-backgrounding','--disable-background-timer-throttling','--disable-features=CalculateNativeWinOcclusion']
 if mode>=2:args['args']=['--enable-features=CalculateNativeWinOcclusion']
 return pw.chromium.launch(**args)
def switch(p,z):
 for t in [p,z]:
  t.context.new_cdp_session(t).send('Emulation.setFocusEmulationEnabled',dict(enabled=False))
 p.bring_to_front()
 p.evaluate("""()=>{window.__observed=[];for(let k of ['blur','focus','visibilitychange','pointerdown','pointerup','pointercancel'])window.addEventListener(k,e=>{if(e.target===window||e.target===document||k.startsWith('pointer'))window.__observed.push([k,e.isTrusted,document.hidden,document.hasFocus()])},true)}""")
if __name__=='__main__':
 with sync_playwright() as pw:
  for mode in range(4):
   b=launch(pw,mode);ctx=b.new_context(offline=True)
   a=ctx.new_page();z=ctx.new_page();a.set_content('<input>');switch(a,z)
   a.click('input');a.mouse.down();z.bring_to_front();z.wait_for_timeout(350)
   print(mode,a.evaluate('[document.visibilityState,document.hasFocus()]'))
   a.bring_to_front();a.mouse.up();print(a.evaluate('window.__observed'))
   b.close()
