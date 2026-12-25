from exercise import *
def scale(tab,name,r):
 p,a=begin(tab,name,r)
 def measure():
  y=getloc(p,'yield',name)
  i=getloc(p,'ingredients',name)
  return [y.evaluate('e=>e.value??e.innerText'),i.inner_text()]
 n,m=fields(p,name)
 write(p,n,marker)
 write(p,m,draft)
 r['initial']=measure()
 r['typed']=values(p,name)==[marker+a,draft]
 if 'plus' in cfg[name]:interact(p,'plus',name)
 else:
  y=getloc(p,'yield',name)
  y.focus()
  y.press('ArrowUp')
  y.press('Tab')
 p.wait_for_timeout(650)
 r['after']=measure()
 r['changed']=r['initial'][0]!=r['after'][0] and r['initial'][1]!=r['after'][1]
 r['kept']=values(p,name)==[marker+a,draft]
 r['both']=r['typed'] and r['changed'] and r['kept']
 p.close()
 q=tab()
 q.wait_for_timeout(640)
 interact(q,'home',name)
 r['end']=values(q,name)
 r['durable']=r['both'] and r['end']==[marker+a,draft] and measure_on(q,name)==r['after'][0]
def measure_on(p,name):
 return getloc(p,'yield',name).evaluate('e=>e.value??e.innerText')
def empty(tab,name,r):
 p,a=begin(tab,name,r)
 write(p,fields(p,name)[1],draft)
 n=fields(p,name)[0]
 n.click()
 p.keyboard.press('Control+z')
 p.wait_for_timeout(500)
 r['empty']=values(p,name)==[a,draft]
 interact(p,'other',name)
 if 'edit' in cfg[name] and not n.is_visible():interact(p,'edit',name)
 start=values(p,name)
 m=fields(p,name)[1]
 m.click()
 p.keyboard.press('Control+Shift+z')
 p.wait_for_timeout(450)
 r['other']=values(p,name)==start and start[1]==''
 interact(p,'home',name)
 if 'edit' in cfg[name] and not n.is_visible():interact(p,'edit',name)
 r['back']=values(p,name)==[a,draft]
 r['all']=r['empty'] and r['other'] and r['back']



