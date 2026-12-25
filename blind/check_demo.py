from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='chrome')
 p=b.new_page(viewport={'width':1280,'height':1220})
 errors=[]
 p.on('pageerror',lambda e:errors.append(str(e)[:150]))
 p.on('console',lambda msg:errors.append(msg.text[:140]) if msg.type=='error' else None)
 p.goto(Path('Try.html').resolve().as_uri())
 p.wait_for_timeout(600)
 for k in ['signup','ledger','rank','player']:
  if k!='signup':p.locator('button[value='+k+']').click();p.wait_for_timeout(650)
  print(k,[f.locator('body').inner_text()[:150] for f in p.frames[1:]],errors[:4],flush=True)
  p.screenshot(path=k+'.png',clip=dict(x=0,y=0,width=1280,height={'signup':890,'ledger':1140,'rank':830,'player':820}[k]))
  if k=='signup':
   p.locator('#vote button').first.click();p.locator('#reveal').click();print(p.locator('#a').inner_text(),p.locator('#b').inner_text())
   with p.expect_download() as d:p.locator('#export').click()
   print(d.value.path().read_text())
  if k=='player':
   for f in p.frames[1:]:print(f.evaluate('[video.readyState,video.currentTime]'))
 p.locator('#fresh').click();p.wait_for_timeout(350)
 print(errors[:10])
 b.close()
