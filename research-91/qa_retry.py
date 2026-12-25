from replay import *
url='http://127.0.0.1:48731'
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 p=b.new_page()
 for key in sets:p.goto(url+'/91/'+key)
 p.goto(url)
 assert p.locator('a[href^="/91/"]').count()==3
 for w in [1280,390]:
  for page,(apps,arms) in sets.items():
   p=b.new_page(viewport=dict(width=w,height=830))
   p.set_default_timeout(4900)
   errors=[]
   p.on('pageerror',lambda e:errors.append(str(e)[:90]))
   p.goto(url+'/91/'+page)
   assert p.locator('#submitVote').is_disabled()
   for i,m in enumerate(['astra','sol']):
    p.select_option('#trial',str(i))
    p.click('#design button:last-child')
    assert p.locator('#submitVote').is_enabled()
    for mode in ['fresh','confirm','cancel','reconnect']:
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
      if mode=='confirm' and arm=='durable':
       cfg=selectors['radio-'+m+'-durable']
       pick=frame.locator(cfg['conflict'])
       if m=='astra':pick.select_option(index=1-pick.evaluate('e=>e.selectedIndex'))
       else:
        p.wait_for_timeout(400)
        pick.evaluate("""e=>{window.probe=[];for(let k of ['pointerdown','pointerup','focus','click'])document.addEventListener(k,x=>probe.push([k,x.target.tagName,x.target.innerText?.slice(0,22)]),true)}""")
        pick.click()
        print(frame.locator('body').evaluate('e=>[probe,document.querySelector("#drafts").innerText]'))
       p.wait_for_timeout(180)
       if field(frame).input_value()==actual and m=='sol':
        pick.click();p.wait_for_timeout(170);print('Second click required',page,m,w,flush=True)
       print(page,m,arm,w,side,repr(actual),repr(field(frame).input_value()),errors,flush=True)
       assert {actual.strip(),field(frame).input_value().strip()}=={'港','Cobalt 481'}
     assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
   print(page,w,errors,flush=True)
   assert not errors
   p.close()
 b.close()




