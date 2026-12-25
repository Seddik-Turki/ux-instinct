from sweep import *
def check(p,z):
 p.wait_for_timeout(760)
 assert angles(z)==[-23,31]
 box=z.locator('#stage').bounding_box()
 assert box and box['height']>80,box
 x,y=grips['left'][:2]
 assert z.evaluate('([x,y])=>pickPanel(canvasCursor({clientX:x,clientY:y}))?.index',[x,y])==0
 p.mouse.move(x,y);p.keyboard.down('Shift');p.mouse.down();p.mouse.move(x+20,y,steps=9);p.mouse.up();p.keyboard.up('Shift')
 a=angles(z)
 assert a[0]!=-23 and a[1]==31,a
 p.keyboard.press('Control+z');assert angles(z)==[-23,31]
 p.keyboard.press('Control+Shift+z');assert angles(z)==a
 return a
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge',args=['--disable-accelerated-2d-canvas'])
 errors=[];results=[]
 for i in range(2):
  p=b.new_page(viewport=dict(width=1280,height=860),screen=dict(width=1280,height=860))
  p.on('pageerror',lambda e:errors.append(str(e)[:100]))
  assert p.goto('http://127.0.0.1:48731/425/Review').ok
  p.select_option('#trial',str(i));p.click('#both')
  for j,c in enumerate('AB'):
   z=p.locator('#panels iframe').nth(j).element_handle().content_frame()
   p.get_by_role('button',name='Full screen '+c,exact=True).click()
   p.wait_for_function("!!document.fullscreenElement")
   a=check(p,z)
   p.evaluate('document.exitFullscreen()');p.wait_for_timeout(500)
   assert angles(z)==a
   with p.context.expect_page() as tab:p.get_by_role('button',name='Open '+c+' in a new tab').click()
   q=tab.value;q.on('pageerror',lambda e:errors.append(str(e)[:100]))
   q.wait_for_load_state()
   assert q.evaluate('window.opener===null')
   t=q.locator('iframe').element_handle().content_frame()
   assert check(q,t)==a
   q.close();assert not errors,errors
   results.append([i,a[0]])
  p.close()
 b.close()
assert sorted(x[1] for x in results[2:])==[-18,-8]
print('4 fullscreen + 4 new tabs, drag undo redo OK')
Path('live.json').write_text(json.dumps(sorted(results)))
