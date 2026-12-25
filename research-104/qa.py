from review104 import *
page=sys.argv[1]
base='control' if page=='Review' else 'bound'
with sync_playwright() as pw:
 browser=pw.chromium.launch(channel='msedge')
 rows=[]
 for width in [1280,390]:
  p=browser.new_page(viewport=dict(width=width,height=850))
  p.set_default_timeout(6500)
  errors=[]
  p.on('pageerror',lambda e:errors.append(str(e)[:130]))
  assert p.goto('http://127.0.0.1:48731/104/'+page).ok
  assert p.locator('#submitVote').is_disabled()
  for i,pair in enumerate(pairs104(base)):
   p.select_option('#trial',str(i))
   p.click('#design button:last-child')
   assert p.locator('#submitVote').is_enabled()
   for mode in modes:
    p.click('#both')
    p.select_option('#scenario',mode)
    p.wait_for_timeout(460)
    for j,side in enumerate('AB'):
     p.click('#solo'+side)
     selected=pair[int(p.evaluate('sides[index]')==j)]
     frame=p.locator('#panels > section > iframe').nth(j).content_frame
     t.cfg=cfg[selected.stem]
     t.note(frame).wait_for()
     if mode!='fresh':
      state=result(selected,mode)
      t.elem(frame,'moon').click()
      p.wait_for_timeout(330)
      assert p.locator('#panels > section').nth(j).locator('p').last.inner_text()==label(selected,mode)
      if 'issue' in state:assert snap(frame)[1:]==['',0,0]
      else:
       assert snap(frame)==state['moon'],(selected.stem,snap(frame),state['moon'])
       t.elem(frame,'glass').click()
       p.wait_for_timeout(320)
       assert snap(frame)==state['glass']
     else:assert not t.msg(frame).input_value()
     assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
     assert not errors,errors
     rows.append([width,selected.stem,mode])
   print(page,width,i,len(rows),flush=True)
  p.close()
 browser.close()
 (here104/('qa'+page+'.json')).write_text(json.dumps(rows))



