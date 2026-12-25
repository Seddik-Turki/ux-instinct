from playwright.sync_api import sync_playwright
import browser,detail_browser
from trial import *
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for j in jobs():
  for folder,module in [('observed',browser),('detail_observed',detail_browser)]:
   path=P(folder,j['id']+'.json')
   if not path.exists():continue
   a=json.loads(read(path))
   backup=P('original_probe',folder+'-'+path.name)
   if backup.exists():continue
   if a.get('incomplete') or (folder=='observed' and j['app'] in ['Signal','Lantern','Archive','Audition']) or (folder=='detail_observed' and j['app'] in ['Lantern','Audition','Archive','Atelier']):
    P('original_probe').mkdir(exist_ok=True)
    backup.write_bytes(path.read_bytes())
    module.inspect(b,j)
 b.close()
