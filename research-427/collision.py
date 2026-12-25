from probe import *
n='show1-astra-control'
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge',args=['--disable-accelerated-2d-canvas'])
 with application(b,out/(n+'.html'),1280) as (tab,errors):
  p=tab();p.wait_for_timeout(850)
  insert(p,n,'label','Tide 77. ');click(p,n,'save')
  insert(p,n,'label','Star 23. ')
  p.locator('button#history').click()
  p.wait_for_timeout(620)
  data=p.evaluate("""()=>['send','reset','history'].map(k=>[k,[...document.querySelectorAll('[id='+k+']')].map(e=>[e.tagName,!!e.onclick]),document.querySelector('dialog').open])""")
  print(data,errors)
  p.screenshot(path='history-button.jpg')
  Path('collision.json').write_text(json.dumps(data))
 b.close()
