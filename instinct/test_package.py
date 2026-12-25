from zipfile import ZipFile
from tempfile import TemporaryDirectory
import subprocess,sys
from playwright.sync_api import sync_playwright
with TemporaryDirectory() as d:
 with ZipFile('Local-review.zip') as z:z.extractall(d)
 proc=subprocess.Popen([sys.executable,'start.py','--quiet'],cwd=d,stdout=subprocess.PIPE,text=True)
 try:
  url=proc.stdout.readline().strip()
  with sync_playwright() as pw:
   b=pw.chromium.launch(channel='chrome')
   p=b.new_page();p.goto(url);p.wait_for_timeout(550)
   p.locator('#fail').click();p.wait_for_timeout(120)
   for frame in p.frames[1:]:
    assert frame.evaluate("db.threads.length")==12
    assert frame.evaluate("db.post(db.threads[0].id,'reply','Trial').then(()=>false,()=>true)")
   p.locator('button[value=orders]').click();p.wait_for_timeout(520)
   for frame in p.frames[1:]:
    frame.locator('[data-search]').first.fill('Juniper')
    frame.wait_for_timeout(420)
    assert frame.locator('[data-pick]:visible').count()==1
   b.close()
   print('Portable mode verified on both sides')
 finally:proc.terminate();proc.wait()
