from pathlib import Path
from playwright.sync_api import sync_playwright
import csv,sys,json,subprocess,tempfile
from zipfile import ZipFile,ZIP_DEFLATED
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='chrome')
 for width in [390,1120]:
  p=b.new_page(viewport=dict(width=width,height=950),device_scale_factor=.75)
  p.goto(Path('Report.html').resolve().as_uri())
  assert p.locator('tbody button').count()==50
  assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
  p.fill('input','chat')
  assert p.locator('tbody button').count()==1
  p.click('tbody button')
  assert p.locator('tr.detail:visible a').count()==2
  p.fill('input','')
  for n in [1,2,3,4,0]:
   p.select_option('select',index=n)
   assert p.locator('tbody button').count()==int(p.inner_text('#count').split()[0])
  if width>500:p.screenshot(path='preview.png')
  p.close()
 b.close()
print('Report interactions verified')
def pack(folder,name):
 paths=[p for p in folder.rglob('*') if p.is_file() and p.suffix in ['.py','.md','.txt','.json','.js','.html','.in','.csv'] and '__pycache__' not in p.parts]
 with ZipFile(name,'w',ZIP_DEFLATED) as z:
  for p in sorted(paths):
   data=p.read_bytes()
   assert not any(x in data.lower() for x in [b'c'+b':\\users',b'c'+b':\\\\users',b'authorization: '+b'bearer',b'openai_'+b'api_key']),p
   z.writestr('ux-instinct/'+p.relative_to(folder).as_posix(),data)
 with ZipFile(name) as z:
  assert z.testzip() is None
  for p in paths:assert z.read('ux-instinct/'+p.relative_to(folder).as_posix())==p.read_bytes()
 print(name,len(paths),Path(name).stat().st_size)
pack(Path('release'),'UX-Instinct-50.zip')
pack(Path('.'),'UX-Instinct-50-Study.zip')
with tempfile.TemporaryDirectory() as tmp:
 with ZipFile('UX-Instinct-50.zip') as z:z.extractall(tmp)
 subprocess.run([sys.executable,'test_router.py'],cwd=Path(tmp)/'ux-instinct',check=True)

