from exercise import *
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for i in [1,3]:
  p=b.new_page(viewport=dict(width=1280,height=860))
  p.on('pageerror',lambda e:print(str(e)[:120]))
  p.goto('http://127.0.0.1:48731/126/Review')
  p.select_option('#trial',str(i))
  j=p.evaluate('sides[index]')
  frame=p.locator('#panels>section>iframe').nth(j).content_frame
  name=f'show{1 if i==1 else 2}-sol-nudge'
  n,m=fields(frame,name)
  p.wait_for_timeout(1000)
  def check():
   print(values(frame,name)[0][:16],values(frame,name)[1],frame.locator('body').evaluate("e=>[Object.keys(e.ownerDocument.defaultView.localStorage).map(k=>[k.substring(0,50),localStorage.getItem(k).includes('Signal 419'),localStorage.getItem(k).includes('Pollen 864')]),e.innerText.slice(-95)]"))
  check()
  write(p,m,draft)
  write(p,n,marker)
  n.press('Tab')
  p.wait_for_timeout(1500)
  check()
  p.click('[data-reopen="'+('AB'[j])+'"]')
  p.wait_for_timeout(1500)
  check()
  p.close()
 b.close()
