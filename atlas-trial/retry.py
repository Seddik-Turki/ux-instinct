from playwright.sync_api import sync_playwright
import browser,detail_browser,sys
from trial import *
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for j in jobs():
  for folder,module in [('observed',browser),('detail_observed',detail_browser)]:
   path=P(folder,j['id']+'.json')
   if not path.exists():continue
   a=json.loads(read(path))
   if a.get('incomplete') or j['id'] in sys.argv:
    P('initial').mkdir(exist_ok=True)
    backup=P('initial',folder+'-'+path.name)
    if not backup.exists():backup.write_bytes(path.read_bytes())
    module.inspect(b,j)
 b.close()
