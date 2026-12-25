from test import *
def persist(p,name,r):
 p.set_default_timeout(5000)
 p.wait_for_timeout(900)
 pick(p,name,'sculpture')
 a=r['start']=coords(p,name)
 m=r['move']=press(p,name,'ArrowRight')
 u=r['undo']=press(p,name,'Control+z')
 v=r['redo']=press(p,name,'Control+Shift+z')
 p.wait_for_timeout(820)

 print(locate(p))
 p.screenshot(path='target.jpg')
 for x,y in [(396,412),locate(p)[:2],(410,395),(425,390)]:
  p.mouse.move(x,y)
  p.wait_for_timeout(120)
  print(x,y,p.evaluate('([x,y])=>[document.elementFromPoint(x,y).tagName,getComputedStyle(document.elementFromPoint(x,y)).cursor]',[x,y]))
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 with application(b,out/'show1-astra-nudge.html',1280) as (tab,errors):persist(tab(),'show1-astra-nudge',{})
 b.close()
