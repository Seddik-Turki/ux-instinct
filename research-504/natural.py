from contextlib import contextmanager
from pathlib import Path
import shutil,tempfile
from playwright._impl import transport
from playwright.sync_api import sync_playwright
@contextmanager
def browser():
 original=transport.compute_driver_executable
 node,cli=original()
 with tempfile.TemporaryDirectory(prefix='visibility-') as tmp:
  folder=Path(tmp)/'package'
  shutil.copytree(Path(cli).parent,folder)
  driver=folder/'lib/coreBundle.js'
  src=driver.read_bytes()
  target=b'"Emulation.setFocusEmulationEnabled", { enabled: true }'
  assert src.count(target)==1
  driver.write_bytes(src.replace(target,target.replace(b'true',b'false')))
  transport.compute_driver_executable=lambda:(node,str(folder/'cli.js'))
  try:
   with sync_playwright() as pw:
    b=pw.chromium.launch(channel='msedge',headless=True,ignore_default_args=['--disable-backgrounding-occluded-windows','--disable-renderer-backgrounding','--disable-background-timer-throttling'])
    try:yield b
    finally:b.close()
  finally:transport.compute_driver_executable=original
if __name__=='__main__':
 with browser() as b:
  ctx=b.new_context(offline=True)
  a=ctx.new_page();z=ctx.new_page();a.set_content('<input>');a.bring_to_front()
  a.evaluate("""()=>{window.events=[];for(let k of ['blur','focus','visibilitychange','pointerdown','pointerup'])window.addEventListener(k,e=>events.push([k,e.isTrusted,document.hidden,document.hasFocus()]),true)}""")
  a.click('input');a.mouse.down();z.bring_to_front();z.wait_for_timeout(450)
  print(a.evaluate('[document.visibilityState,document.hasFocus()]'))
  a.bring_to_front();a.mouse.up();print(a.evaluate('events'))
