from bounds import *
with browser() as b:
 p=b.new_page()
 errors=[]
 p.on('pageerror',lambda err:errors.append(str(err)))
 p.goto(Path('examples.html').resolve().as_uri())
 for a in range(4):
  for i in range(7):
   p.select_option('#app',index=a);p.select_option('#size',index=i)
   assert p.evaluate("async()=>{await Promise.all([...document.images].map(i=>i.decode()));return [...document.images].every(i=>i.naturalWidth==[320,320,360,375,349,349,375][size.selectedIndex])&&statusline.innerText.length>0}")
 assert not errors
 print('28 views passed')

