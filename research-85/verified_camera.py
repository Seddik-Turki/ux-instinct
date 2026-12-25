from gestures import *
def turned(tab,r,f):
 p=tab()
 def mode(word):
  target=p.get_by_role('button',name=re.compile(word,re.I))
  if target.count():
   target.first.click()
   p.wait_for_timeout(280)
   return True
  return False
 r['mode']=mode('orbit')
 a=r['a']=shot(p)
 box=canvas(p).bounding_box()
 x=box['x']+box['width']*.55
 y=box['y']+box['height']*.19
 p.mouse.move(x,y)
 p.mouse.down()
 p.mouse.move(x+70,y+5,steps=9)
 p.mouse.up()
 b=r['b']=shot(p,400)
 r['orbit']=sum(d(a,b,i)>4 for i in range(3))>=2
 if not r['orbit']:return
 if r['mode']:assert mode('move|drag|select|arrange|place|edit'), 'Check mode control'
 z=r['z']=move(p,b)
 r['dragAfterOrbit']=valid(b,z)
 if not r['dragAfterOrbit']:return
 p.get_by_role('button',name=re.compile('reset|home|initial|default',re.I)).first.click()
 t=r['t']=shot(p,750)
 r['cameraOnly']=others(a,t)<=3 and d(a,t)>8

if __name__=='__main__':run(turned,'.verified')

