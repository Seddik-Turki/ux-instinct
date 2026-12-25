from deck import *
from playwright.sync_api import sync_playwright
import traceback
P('observed').mkdir(exist_ok=True)
def inspect(browser,j):
 uid=j['id']
 url='http://127.0.0.1:9897/'
 app=pagecode(uid,False)
 c=browser.new_context(viewport={'width':1280,'height':800},locale='en-US',timezone_id='UTC',service_workers='block')
 c.route('**/*',lambda r:r.fulfill(status=200,content_type='text/html; charset=utf-8',body=app) if r.request.url.split('?')[0]==url else r.abort())
 p=c.new_page();p.set_default_timeout(2400);p.set_default_navigation_timeout(15000)
 err=[]
 p.on('pageerror',lambda x:err.append(str(x)[:150]))
 p.on('dialog',lambda d:d.dismiss())
 def state():
  return p.evaluate("""()=>({text:document.body.innerText.slice(0,1800),overflow:document.documentElement.scrollWidth-innerWidth,controls:[...document.querySelectorAll('input,button,a,select,textarea,[role=button],[tabindex],canvas,[contenteditable]')].filter(x=>x.getBoundingClientRect().width>0).map(x=>[x.tagName,x.id,x.type,x.placeholder,x.title,x.getAttribute('aria-label'),x.textContent.trim().slice(0,50)].filter(Boolean).join('/')).slice(0,50)})""")
 a={'id':uid,'app':j['app'],'errors':err}
 try:
  p.goto(url);p.wait_for_timeout(350)
  a['desktop']=state()
  p.keyboard.press('Tab')
  a['tab']=p.evaluate("()=>document.activeElement.tagName")
  p.set_viewport_size({'width':375,'height':720});p.wait_for_timeout(180);a['phone']=state()
  p.set_viewport_size({'width':1280,'height':800});p.wait_for_timeout(120)
  a['initialErrors']=list(err)
  from probes import probe
  a['exercise']=probe(p,j['app'])
 except Exception as ex:a['incomplete']=str(ex)[:240]
 finally:c.close()
 write(P('observed',uid+'.json'),a)
 print(uid,a.get('incomplete','')[:30],flush=True)
if __name__=='__main__':
 verify()
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge',headless=True)
  seen=set()
  while True:
   todo=[j for i,j in enumerate(jobs()) if ('part' not in sys.argv or i%3==int(sys.argv[-1])) if j['id'] not in seen and P('runs',j['id']+'.json').exists() and (not P('observed',j['id']+'.json').exists() or j['app'] in sys.argv or 'all' in sys.argv)]
   for j in todo:
    inspect(b,j)
    seen.add(j['id'])
   if 'watch' not in sys.argv or len(list(P('observed').glob('*.json')))==96 or P('generation.done').exists():break
   if not todo:time.sleep(8)
  b.close()


