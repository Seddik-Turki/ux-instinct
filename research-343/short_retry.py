from rotate import *
from check import angles
n='show2-astra-nudge'
f=out/(n+'.html')
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 with application(b,f,1280) as (tab,errors):
  p=tab();p.set_viewport_size(dict(width=736,height=375));p.wait_for_timeout(610)
  top(p,n)
  p.locator('canvas:visible').first.evaluate("c=>c.scrollIntoView({block:'center',behavior:'instant'})")
  p.wait_for_timeout(320)
  a=view(p,n,'before',out/(n+'.short2.before.jpg'))
  assert p.evaluate("document.elementFromPoint(304,196)?.tagName==='CANVAS'")
  p.mouse.move(304,196);p.mouse.down()
  for j in range(1,12):p.mouse.move(*stroke([368,158],[304,196],j*2))
  p.mouse.up()
  d=view(p,n,'after',out/(n+'.short2.after.jpg'))
  start=angles(f,a);end=angles(f,d)
  assert start[1:]==end[1:] and abs(signed(start[0]-end[0])-22)<3 and not errors,(start,end,errors)
  print(start,end)
  f.with_suffix('.short2').write_text(json.dumps(dict(source=matches(f)['output'],start=start,end=end,errors=errors)))
 b.close()
