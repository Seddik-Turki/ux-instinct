from review import *
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 p=b.new_page(viewport={'width':1440,'height':930})
 p.set_default_timeout(3500)
 errors=[]
 p.on('pageerror',lambda e:errors.append(str(e)[:140]))
 p.goto(P('Compare.html').resolve().as_uri())
 results={}
 for i in range(4):
  p.select_option('#app',str(i))
  p.wait_for_timeout(500)
  p.locator('#size').select_option('390')
  p.locator('#size').select_option('1280')
  p.click('#reveal')
  for idx in range(2):
   label=p.locator('strong').nth(idx).inner_text()
   key=p.locator('#app option:checked').inner_text()+' '+label
   result=results[key]={}
   try:
    f=p.frames[1+idx]
    field=f.locator('textarea').first
    field.fill('check word')
    if 'Nightshift' in key:
     rooms=f.locator('nav button')
     start=next(j for j in range(rooms.count()) if rooms.nth(j).get_attribute('aria-current')=='page')
     rooms.nth((start+1)%3).press('Enter')
     empty=field.input_value()==''
     rooms.nth(start).press('Enter')
     result['draft']=empty and field.input_value()=='check word'
     field.focus()
     field.evaluate("""el=>el.dispatchEvent(new KeyboardEvent('keydown',{key:'Enter',keyCode:229,bubbles:true,cancelable:true}))""")
     result['ime229']=field.input_value()=='check word'
     field.fill('second phrase')
     field.press('Shift+Enter')
     result['newline']='\n' in field.input_value()
     field.press('Enter')
     result['send']=not field.input_value() and 'second phrase' in f.locator('body').inner_text()
    else:
     field.press('f')
     result['typing']=field.input_value().endswith('f') and not f.evaluate("!!document.fullscreenElement")
     canvas=f.locator('canvas[tabindex]').first
     canvas.focus()
     canvas.press('f')
     p.wait_for_timeout(320)
     result['fullscreen']=f.evaluate('!!document.fullscreenElement')
     if result['fullscreen']:
      f.evaluate('document.exitFullscreen()')
      p.wait_for_timeout(250)
   except Exception as e:result['error']=str(e)[:390]
   print(key,result,flush=True)
  p.click('#votes button:nth-child(2)')
  p.locator('section button').first.click()
  p.locator('section button').first.click()
 p.reload()
 assert '4 of 4' in p.inner_text('#count')
 with p.expect_download() as d:p.click('#download')
 assert len(d.value.path().read_text().splitlines())==5
 print('errors',errors)
 P('interactions.json').write_text(json.dumps(dict(results=results,errors=errors),indent=2))
 b.close()


