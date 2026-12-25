from trial import *
with browser() as b:
 for f,p,errors in each(b):
  if f.stem!=names[2]:continue
  p.add_style_tag(content=spacing)
  for side in ['original','repair']:
   if side=='repair':p.add_style_tag(content=patch(f))
   p.wait_for_timeout(400)
   p.evaluate("()=>window.scrollTo({top:document.querySelector('#saveEdition').getBoundingClientRect().top+scrollY-300,left:0,behavior:'instant'})")
   p.wait_for_timeout(330)
   print(p.locator('#saveEdition').bounding_box(),p.evaluate('scrollX'))
   p.screenshot(path=side+'.png')
  break

