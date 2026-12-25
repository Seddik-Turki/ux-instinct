from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 p=b.new_page(has_touch=True)
 p.set_content('<body style="touch-action:none"><canvas width="800" height="600"></canvas>')
 p.evaluate("""()=>{window.tr=[];for(let k of ['pointerdown','pointermove','pointercancel','pointerup'])addEventListener(k,e=>tr.push([k,e.pointerId, e.clientX]),true)}""")
 c=p.context.new_cdp_session(p)
 for k,pts in [('Start',[100]),('Start',[100,200]),('Move',[123,240]),('End',[240]),('Move',[150]),('End',[])]:
  try:c.send('Input.dispatchTouchEvent',dict(type='touch'+k,touchPoints=[dict(id=i+1,x=x,y=60) for i,x in enumerate(pts)]))
  except Exception as e:print(str(e)[:140])
  print(k,p.evaluate('tr.splice(0)'))
 b.close()
