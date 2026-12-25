from review import *
page=sys.argv[1]
base='control' if page=='Review' else 'isolated'
with sync_playwright() as pw:
 browser=pw.chromium.launch(channel='msedge')
 rows=[]
 for width in [1280,390]:
  p=browser.new_page(viewport=dict(width=width,height=850))
  p.set_default_timeout(6500)
  errors=[]
  p.on('pageerror',lambda e:errors.append(str(e)[:130]))
  assert p.goto('http://127.0.0.1:48731/99/'+page).ok
  assert p.locator('#submitVote').is_disabled()
  for i,pair in enumerate(pairs99(base)):
   p.select_option('#trial',str(i))
   p.click('#design button:last-child')
   assert p.locator('#submitVote').is_enabled()
   for mode in ['fresh']+cases+['replace']:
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
      state=read(work/'outputs'/(selected.stem+'.'+mode))
      expected=[state['moon']] if mode=='replace' else state['views']
      for room in range(len(expected)):
       t.elem(frame,'moon' if not room else 'glass').click()
       p.wait_for_timeout(220)
       actual=snap(frame)
       assert actual==expected[room],(selected.stem,width,mode,room,actual,expected[room])
     else:assert not t.msg(frame).input_value()
     assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
     assert not errors,errors
     rows.append([width,selected.stem,mode])
   print(page,width,i,len(rows),flush=True)
  p.close()
 browser.close()
 (work/('qa'+page+'.json')).write_text(json.dumps(rows))


