import sys,html
from pathlib import Path
sys.path.insert(0,str(Path('../research-518').resolve()))
from jobs import *
from playwright.sync_api import sync_playwright
rows=read(Path('manifest.json'))
def app(i):
 r=rows[i-1]
 return next(f for n,run,m,a,f,_ in jobs() if (n,run,m,a)==(r['n'],r['run'],r['model'],r['arm']))
fix="""()=>{for(const svg of document.querySelectorAll('svg.icon')){svg.setAttribute('viewBox','0 0 24 24');svg.style.cssText+='fill:none;stroke:currentColor;stroke-width:1.65;stroke-linecap:round;stroke-linejoin:round'}}"""
dock="""()=>{document.head.insertAdjacentHTML('beforeend','<style>#jump:not([hidden]){display:flex;position:static;align-self:center;transform:none;margin:3px auto 7px;flex:none;width:max-content;max-width:100%;}</style>')}"""
def openapp(p,i,w,wrapped):
 f=app(i)
 a=render(f).replace('__SAVED__','[]') if wrapped else f.read_text(encoding='utf8')
 p.set_viewport_size(dict(width=w,height=844 if w==390 else 860))
 markup='<meta charset=utf-8><style>body{margin:0}iframe{border:none;width:100vw;height:100vh}</style><iframe sandbox="allow-scripts allow-forms" srcdoc="'+html.escape(a,quote=True)+'"></iframe>'
 p.route('http://127.0.0.1:48731/offline',lambda route:route.fulfill(body=markup,content_type='text/html; charset=utf-8'),times=1)
 p.goto('http://127.0.0.1:48731/offline',wait_until='domcontentloaded')
 p.wait_for_timeout(900)
 return p.frames[1]
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge',args=['--disable-accelerated-2d-canvas'])
  p=b.new_page(offline=True);p.set_default_timeout(18000);p.route('**/*',lambda r:r.abort())
  for i in [36,11,27,32]:
   for w in [390,1280]:
    for wrapped in [True,False]:
     name=f'{i}-{w}-{int(wrapped)}'
     f=openapp(p,i,w,wrapped)
     p.screenshot(path=name+'.jpg',quality=90)
     if i==36:
      print(name,f.evaluate("""()=>{let s=document.querySelector('#rooms-toggle svg');return [s.getAttribute('viewBox'),getComputedStyle(s).stroke,getComputedStyle(s).fill,document.querySelector('#i-menu').outerHTML]}"""),flush=True)
      f.evaluate(fix)
     elif i==11:
      print(name,f.evaluate("""()=>{let m=document.querySelector('#messages');return [document.querySelector('#pinned').getBoundingClientRect().bottom,m.getBoundingClientRect().top,m.scrollTop,m.scrollHeight-m.clientHeight]}"""),flush=True)
      f.evaluate("document.querySelector('#messages').scrollTop=0")
     else:
      def state():
       return f.evaluate("""()=>{let j=document.querySelector('#jump'),m=document.querySelector('#feed')||document.querySelector('#messages'),r=j.getBoundingClientRect();return [j.hidden,Math.round(r.top-m.getBoundingClientRect().bottom),Math.round(m.scrollHeight-m.clientHeight-m.scrollTop),document.documentElement.scrollWidth-innerWidth]}""")
      pre=state()
      f.evaluate(dock)
      p.wait_for_timeout(250)
      post=state()
      if not post[0]:
       p.screenshot(path=name+'-dock.jpg',quality=90)
       f.locator('#jump').click()
       p.wait_for_timeout(450)
      print(name,pre,post,state(),flush=True)
     p.wait_for_timeout(200)
     p.screenshot(path=name+'-after.jpg',quality=90)
  b.close()

