from scan import *
from PIL import Image,ImageChops
from io import BytesIO
from re import compile as pattern
def check(b,i,f):
 with application(b,f,1280) as (tab,errors):
  p=tab();p.wait_for_timeout(750);p.set_default_timeout(4000)
  def pic(tag):
   p.wait_for_timeout(430)
   return Image.open(BytesIO(p.screenshot(path=f'z{i}-{tag}.png'))).convert('RGB').crop((280,336,560,563))
  def diff(a,b):return sum(max(x)>15 for x in ImageChops.difference(a,b).getdata())
  a=pic('start')
  plus=p.get_by_role('button',name=pattern('zoom in',re.I))
  if plus.count():plus.first.click()
  else:
   p.mouse.click(145,405);p.mouse.wheel(0,-155)
  p.mouse.move(20,20)
  z=pic('zoom')
  d={'errors':errors,'method':'button' if plus.count() else 'wheel','start':diff(a,z)}
  for j in range(60):
   p.keyboard.press('Tab')
   if p.evaluate('document.activeElement.matches("input[type=range]")'):
    t=pic('focus')
    d.update(focus=diff(t,z),original=diff(a,t),scroll=p.evaluate('scrollY'),tabs=j+1)
    break
  print(i,d,flush=True)
  Path(f'z{i}.json').write_text(json.dumps(d))
with browser() as b:
 for i,f in enumerate(sorted((root/'outputs').glob('screen*.html'))):
  try:check(b,i,f)
  except Exception as e:print(i,str(e)[:80],flush=True)
