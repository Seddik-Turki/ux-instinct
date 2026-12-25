from playwright.sync_api import sync_playwright
from pathlib import Path as P
import sys,subprocess
live='live' in sys.argv
if live:
 proc=subprocess.Popen([sys.executable,'serve.py','--quiet'],stdout=subprocess.PIPE,text=True)
 url=proc.stdout.readline().strip()
else:url=P('Compare.html').resolve().as_uri()
try:
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='chrome')
  p=b.new_page(viewport=dict(width=1490,height=1020),accept_downloads=True)
  p.set_default_timeout(4500)
  err=[];p.on('pageerror',lambda e:err.append(str(e)[:170]))
  p.goto(url);p.wait_for_timeout(500)
  for k in p.evaluate("Object.keys(pairs)"):
   p.evaluate("""k=>{let [mode,a,m,r]=k.split('|');$('mode').value=mode;app=a;$('model').value=m;$('rep').value=r;read()}""",k)
   p.wait_for_timeout(400)
   if k.startswith('base|') and k.endswith('astra|1'):p.screenshot(path=('live-' if live else '')+k.split('|')[1]+'.png')
   for idx,f in enumerate(p.frames[1:]):
    try:
     if not f.evaluate("document.body.innerText.trim().length>65 && !!window.db"):print('EMPTY',k,idx,flush=True)
    except Exception as e:print(k,idx,str(e)[:140])
   if err:print('ERROR',k,err[:3],flush=True);err.clear()
  p.locator('#reason').fill('Focus, then "Undo"');p.locator('#vote button').first.click();p.locator('#show').click()
  print('reveal',p.locator('.label').all_text_contents(),flush=True)
  with p.expect_download() as dl:p.locator('#save').click()
  print(dl.value.path().read_text())
  p.locator('#fail').click();p.locator('#delay').click()
  p.locator('.strip button').first.click()
  p.select_option('#width','390')
  assert p.frames[1].evaluate("innerWidth")==390
  p.locator('#reset').click();p.wait_for_timeout(700)
  print('frames after reset',[f.evaluate("document.body.innerText.length") for f in p.frames[1:]],flush=True)
  b.close()
finally:
 if live:proc.terminate();proc.wait()


