from pathlib import Path as P
from playwright.sync_api import sync_playwright
import sys,csv,json
target=sys.argv[1]
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 p=b.new_page(viewport={'width':1440,'height':960},accept_downloads=True)
 p.set_default_timeout(4000)
 err=[];p.on('pageerror',lambda e:err.append(str(e)[:140]))
 p.on('dialog',lambda d:d.dismiss())
 p.goto(target if target.startswith('http') else P(target).resolve().as_uri())
 p.wait_for_timeout(700)
 keys=p.evaluate('Object.keys(pairs)')
 print(len(keys),flush=True)
 assert len(keys)==48
 assert len(p.frames)==3
 p.screenshot(path='preview.png')
 for k in keys:
  p.evaluate("""k=>{const [m,a,model,rep]=k.split('|');app=a;$('model').value=model;$('rep').value=rep;read()}""",k)
  p.wait_for_timeout(390)
  assert p.locator('.label').all_text_contents()==['Blind review']*2
  for i,f in enumerate(p.frames[1:]):
   try:
    if not f.evaluate("document.body.innerText.trim().length>20 || document.querySelector('canvas')!==null"):print('EMPTY',k,i,flush=True)
   except Exception as e:print('UNVERIFIED',k,i,str(e)[:120],flush=True)
  if err:print('ERROR',k,err[:2],flush=True);err.clear()
 p.fill('#reason','First, "Test"')
 p.locator('#vote button').first.click()
 p.click('#show')
 labels=p.locator('.label').all_text_contents()
 print(labels,flush=True)
 assert any('No skill' in x for x in labels) and any('UX Instinct' in x or 'Selector silent' in x for x in labels)
 with p.expect_download() as dl:p.click('#save')
 rows=list(csv.DictReader(dl.value.path().read_text(encoding='utf8').splitlines()))
 assert len(rows)==1 and rows[0]['note']=='First, "Test"' and rows[0]['vote']=='A'
 p.locator('#vote button').first.click()
 p.fill('#reason','')
 p.set_input_files('#csv',dl.value.path())
 p.wait_for_function("document.getElementById('status').textContent.includes('Imported 1')")
 assert p.locator('#reason').input_value()=='First, "Test"'
 p.click('#next');assert p.evaluate('key()')!=keys[-1]
 p.locator('.strip button').first.click()
 p.select_option('#width','375')
 active=p.locator('iframe[title="Build A"]').element_handle().content_frame()
 active.wait_for_function("innerWidth===375",timeout=6000)
 assert active.evaluate("innerWidth")==375
 p.click('#reset');p.wait_for_timeout(700)
 assert len(p.frames)==3
 p.reload();p.wait_for_timeout(750)
 assert p.inner_text('#progress').startswith('1 / ')
 print('PASS',flush=True)
 b.close()

