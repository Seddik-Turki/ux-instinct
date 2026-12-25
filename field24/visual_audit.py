from deck import *
from playwright.sync_api import sync_playwright
import base64
verify()
dest=P('first-look');dest.mkdir(exist_ok=True)
pairs=json.loads(read('pairs.json'))
def worker(n):
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for i,(k,ids) in enumerate(pairs.items()):
   if i%3!=n:continue
   for u in ids:
    path=dest/(u+'.jpg')
    if path.exists():continue
    c=b.new_context(viewport={'width':1280,'height':800},service_workers='block')
    url='http://127.0.0.1:9897/'
    html=pagecode(u,False)
    c.route('**/*',lambda r:r.fulfill(status=200,content_type='text/html; charset=utf-8',body=html) if r.request.url==url else r.abort())
    p=c.new_page();p.on('dialog',lambda d:d.dismiss())
    p.goto(url);p.wait_for_timeout(520)
    p.screenshot(type='jpeg',quality=86,path=str(path),animations='disabled')
    c.close()
   print(i,flush=True)
  b.close()
if __name__=='__main__':
 with cf.ThreadPoolExecutor(3) as pool:list(pool.map(worker,range(3)))
