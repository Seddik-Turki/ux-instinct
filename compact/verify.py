"""Validate local installs and reported outcomes. Run after report.py."""
from install import apply
from metrics import *
from playwright.sync_api import sync_playwright
import zipfile
def validate_install():
 with tempfile.TemporaryDirectory() as tmp:
  d=Path(tmp);p=d/'AGENTS.md'
  for mode in ['lean','micro']:
   apply(d,mode)
   assert p.read_bytes()==(root/(mode+'.md')).read_bytes()
   assert apply(d,mode)=='Already installed'
   apply(d,'remove');assert p.read_bytes()==b''
  before='Original ü\r\n'.encode()
  p.write_bytes(before)
  apply(d,'micro');apply(d,'lean')
  with p.open('ab') as f:f.write(b'Later')
  apply(d,'remove')
  assert p.read_bytes()==before+b'Later'
  for conflict in [(Path('activation/package/project.md')).read_bytes(),b'<!-- ux-instinct:begin -->\nchanged\n<!-- ux-instinct:end -->']:
   p.write_bytes(conflict)
   try:apply(d,'lean')
   except ValueError:pass
   else:raise AssertionError
   assert p.read_bytes()==conflict
def verify():
 validate_install()
 rows=collect()
 assert len(rows)==128
 keys=[(r['task'],r['host'],r['block']) for r in select(rows,'full')]
 assert len(set(keys))==32
 for mode in modes:
  assert keys==[(r['task'],r['host'],r['block']) for r in select(rows,mode)]
 assert len(list(csv.DictReader((root/'scores.csv').open())))==128
 choice=read(root/'choice.json')['choice']
 with sync_playwright() as pw:
  browser=pw.chromium.launch(channel='chrome')
  p=browser.new_page()
  errors=[]
  p.on('pageerror',lambda e:errors.append(str(e)))
  p.goto((root/'Report.html').resolve().as_uri())
  for width in [1280,390]:
   p.set_viewport_size(dict(width=width,height=950))
   for m in ['none','lean','micro']:
    for task,host in [*groups,(None,None)]:
     p.select_option('#mode',m)
     p.select_option('#filter',host or task or 'all')
     assert p.evaluate('document.documentElement.scrollWidth')==width
     r=select(rows,m,task,host)
     assert str(total(r,'passed'))+'/'+str(total(r,'eligible')) in p.inner_text('#top')
     assert p.locator('#cost tbody tr').count()==4
   p.select_option('#mode',choice if choice!='full' else 'lean')
   if width==1280:p.screenshot(path=str(root/'preview.png'))
  assert not errors,errors
  browser.close()
 print('128 candidates, 32 matched sets, score hashes, installer and report checks passed.')
if __name__=='__main__':verify()
