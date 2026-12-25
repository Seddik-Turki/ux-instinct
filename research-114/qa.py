from camera import *
page=sys.argv[1]
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 tests=[]
 for w in [1280,390]:
  p=b.new_page(viewport=dict(width=w,height=850))
  p.set_default_timeout(6500)
  errors=[]
  p.on('pageerror',lambda e:errors.append(str(e)[:120]))
  assert p.goto('http://127.0.0.1:48731/114/'+page).ok
  assert p.locator('#submitVote').is_disabled()
  assert p.locator('#trial option').count()==4
  for i in range(4):
   p.select_option('#trial',str(i))
   p.click('#design button:last-child')
   assert p.locator('#submitVote').is_enabled()
   p.click('summary')
   for j,side in enumerate('AB'):
    p.click('#solo'+side)
    f=p.locator('#panels > section > iframe').nth(j)
    frame=f.content_frame
    c=frame.locator('canvas').first
    c.wait_for()
    p.wait_for_timeout(340)
    assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
    r=dict(width=w,index=i,side=side,canvas=c.evaluate('e=>e.offsetWidth'))
    if w==1280 and i==0:
     f.evaluate("f=>{f.style.width='1280px';f.style.height='860px';f.style.position='fixed';f.style.top='0';f.style.left='0';f.style.zIndex='1000'}")
     p.wait_for_timeout(550)
     x,y=c.evaluate(find)[0][:2]
     p.locator('[data-arm=blur]').evaluate('b=>b.click()')
     p.wait_for_timeout(200)
     p.mouse.move(x,y)
     p.mouse.down()
     p.mouse.move(x+52,y+23,steps=9)
     p.mouse.up()
     p.wait_for_timeout(250)
     r['notice']=p.locator('output').nth(j).inner_text()
     assert r['notice']=='Focus loss simulated',r
     f.evaluate("f=>f.removeAttribute('style')")
    tests.append(r)
   p.click('#behavior button:last-child')
   p.click('#both')
  assert not errors,errors
  print(page,w,len(tests),flush=True)
  p.close()
 b.close()
 Path('qa'+page+'.json').write_text(json.dumps(tests))

