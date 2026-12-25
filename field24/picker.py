from trial import *
from playwright.sync_api import sync_playwright
from deck import pagecode
import probes
P('picker').mkdir(exist_ok=True)
def run_picker(browser,j):
 u=j['id'];c=browser.new_context(viewport={'width':1280,'height':800},service_workers='block')
 url='http://127.0.0.1:9897/'
 html=pagecode(u,False)
 c.route('**/*',lambda r:r.fulfill(status=200,content_type='text/html; charset=utf-8',body=html) if r.request.url.split('?')[0]==url else r.abort())
 p=c.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)[:150]))
 p.on('dialog',lambda d:d.dismiss())
 try:
  p.goto(url);p.wait_for_timeout(150)
  res=probes.probe(p,j['app'],True)
  write('picker/'+u+'.json',dict(result=res['attachment'],errors=errors))
  print(u,res['attachment']['signal'],errors,flush=True)
 finally:c.close()
def part(n):
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for i,j in enumerate(jobs()):
   if j['app'] in list(cases)[:3] and i%3==n and P('runs',j['id']+'.json').exists() and not P('picker',j['id']+'.json').exists():run_picker(b,j)
  b.close()
if __name__=='__main__':
 with cf.ThreadPoolExecutor(3) as pool:list(pool.map(part,range(3)))
