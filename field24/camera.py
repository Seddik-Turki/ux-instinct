from trial import *
from deck import pagecode
from playwright.sync_api import sync_playwright
P('camera').mkdir(exist_ok=True)
def inspect(b,j):
 c=b.new_context(viewport={'width':1280,'height':800},service_workers='block')
 url='http://127.0.0.1:9897/';html=pagecode(j['id'],False)
 c.route('**/*',lambda r:r.fulfill(status=200,content_type='text/html; charset=utf-8',body=html) if r.request.url.split('?')[0]==url else r.abort())
 p=c.new_page();p.set_default_timeout(3800);p.set_default_navigation_timeout(16000)
 p.on('dialog',lambda d:d.dismiss())
 def test():
  p.goto(url);p.wait_for_timeout(250)
  reset=p.get_by_role('button',name=re.compile('reset (?:view|camera|orbit|position)|home view|original view|default view|restore view|^reset$|^home$',re.I))
  if not reset.count():return False,'No matching camera reset button'
  el=max(p.locator('canvas:visible,svg:visible').all(),key=lambda x:x.evaluate('e=>e.clientWidth*e.clientHeight'))
  el.scroll_into_view_if_needed()
  box=el.bounding_box()
  x=int(box['x']+box['width']*.52);y=int(box['y']+box['height']*.48)
  def capture():
   p.mouse.move(1,1);p.wait_for_timeout(240)
   return digest(el.screenshot(animations='disabled'))[:16]
  orig=capture();idle=capture()
  if orig!=idle:return None,['Unstable before input',orig,idle]
  p.mouse.move(x,y);p.keyboard.down('Shift');p.mouse.down();p.mouse.move(x+43,y+14,steps=5);p.mouse.up();p.keyboard.up('Shift')
  drag=capture()
  p.mouse.move(x,y);p.mouse.wheel(0,-150);zoom=capture()
  reset.first.click();p.wait_for_timeout(450);after=capture()
  return bool(orig!=drag and drag!=zoom and orig==after),dict(initial=orig,drag=drag,wheel=zoom,reset=after)
 try:status,proof=test()
 except Exception as e:status,proof=None,str(e)[:190]
 finally:c.close()
 write(P('camera',j['id']+'.json'),dict(signal=status,proof=proof))
 print(j['id'],status,flush=True)
def portion(n):
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for i,j in enumerate(jobs()):
   if i%2==n and j['app'] in list(cases)[3:6] and not P('camera',j['id']+'.json').exists() and P('runs',j['id']+'.json').exists():inspect(b,j)
  b.close()
if __name__=='__main__':
 verify()
 with cf.ThreadPoolExecutor(2) as tp:list(tp.map(portion,[0,1]))
