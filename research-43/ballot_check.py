from playwright.sync_api import sync_playwright
from pathlib import Path
root=Path(__file__).resolve().parent
studies=[(38,'Review'),(40,'Review'),(40,'After-Reopen'),(43,'Review'),(43,'Conflict'),(49,'Review'),(49,'Conflict')]
def export(b):
 files=[]
 for n,s in studies:
  p=b.new_page(offline=True)
  p.goto((root.parent/f'research-{n}/{s}.html').as_uri())
  p.click('#design button:first-child')
  p.click('#behavior button:nth-child(2)')
  p.select_option('#trial','1')
  p.click('#design button:nth-child(3)')
  p.click('#show')
  p.click('#behavior button:first-child')
  with p.expect_download() as dl:p.click('#export')
  d=dl.value
  files.append(dict(name=d.suggested_filename,mimeType='text/csv',buffer=d.path().read_bytes()))
  p.close()
 return files
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 files=export(b)
 for w in (390,1280):
  p=b.new_page(offline=True,viewport=dict(width=w,height=940))
  p.set_default_timeout(4800)
  errors=[]
  p.on('pageerror',lambda e:errors.append(str(e)))
  p.goto((root/'Ballots.html').as_uri())
  p.set_input_files('#files',files)
  p.locator('#study option').nth(6).wait_for(state='attached')
  for key in ('38','40','40-recovery','43','43-recovery','49','49-recovery'):
   p.select_option('#study',key)
   assert '1 of 1' in p.inner_text('#split'),p.inner_text('#split')
   assert '1 after reveal' in p.inner_text('#excluded')
   assert p.locator('tbody tr,table>tr').count()==2
   assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
   for m in p.locator('#model option').all():p.select_option('#model',m.get_attribute('value'))
   p.select_option('#model','all')
  p.set_input_files('#files',files[-1])
  p.wait_for_timeout(180)
  assert p.locator('#study option').count()==7
  p.set_input_files('#files',dict(name='ux-instinct-round43.csv',mimeType='text/csv',buffer=b'<b>bad</b>'))
  p.wait_for_selector('#issues:not(:empty)')
  assert p.locator('#study option').count()==7
  p.click('#clear')
  assert not p.locator('#analysis').is_visible()
  assert p.evaluate('localStorage.length')==0
  assert not errors,errors
  print('Ballots OK',w,flush=True)
  p.close()
 b.close()
