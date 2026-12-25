from gallery_build import *
import tempfile,os
from contextlib import chdir
with tempfile.TemporaryDirectory() as td,chdir(td):
 import gallery_build as g
 g.lab=Path.cwd()
 g.models=['gpt-6.2-sol']
 shutil.copyfile(root/'visual.js',g.lab/'visual.js')
 g.build()
 data=Path('Review.html').read_text(encoding='utf8')
 assert 'Round 388 · Canopy' in data
 assert 'message.final' in data and 'drag.release' in data
 print('Local draft bytes',len(data))
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  p=b.new_page()
  errors=[]
  p.on('pageerror',lambda e:errors.append(str(e)[:90]))
  p.goto(Path('Review.html').resolve().as_uri());p.wait_for_timeout(950)
  print('views',p.locator('#panels iframe').count(),'frames',p.locator('#lookWidth option').count(),errors)
  b.close()
 os.chdir(root)
