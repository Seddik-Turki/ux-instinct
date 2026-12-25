from replay import *
url='http://127.0.0.1:48731'
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 p=b.new_page()
 p.goto(url)
 assert p.locator('a[href^="/90/"]').count()==3
 for w in [1280,390]:
  for page,(apps,arms) in sets.items():
   p=b.new_page(viewport=dict(width=w,height=830))
   p.set_default_timeout(4900)
   errors=[]
   p.on('pageerror',lambda e:errors.append(str(e)[:90]))
   p.goto(url+'/90/'+page)
   assert p.locator('#submitVote').is_disabled()
   for i,m in enumerate(['astra','sol']):
    p.select_option('#trial',str(i))
    p.click('#design button:last-child')
    assert p.locator('#submitVote').is_enabled()
    for mode in ['confirm','cancel']+(['restore'] if m=='sol' and page!='Messages' else []):
     p.click('#both')
     p.select_option('#scenario',mode)
     p.wait_for_timeout(330)
     for j,side in enumerate('AB'):
      p.click('#solo'+side)
      frame=p.locator('iframe').nth(j).content_frame
      arm=arms[int(p.evaluate('sides[index]')==j)]
      expected=data(apps[0],m,arm,mode)[1]
      field(frame).wait_for()
      actual=field(frame).input_value()
      assert actual==expected,(page,m,mode,arm,w,actual[:26],expected[:26])
     assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
   print(page,w,errors,flush=True)
   assert not errors
   p.close()
 b.close()

