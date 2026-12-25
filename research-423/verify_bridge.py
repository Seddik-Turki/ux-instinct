from probe import *
import compare
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge',args=['--disable-accelerated-2d-canvas'])
 for n in cfg:
  p=b.new_page(viewport=dict(width=1280,height=860))
  p.set_default_timeout(14000)
  errors=[]
  p.on('pageerror',lambda e:errors.append(str(e)[:155]))
  p.route('http://127.0.0.1:48731/mock',lambda rt:rt.fulfill(content_type='text/html',body='<body style="margin:0"><iframe style="border:0;width:100vw;height:100vh" sandbox="allow-scripts"></iframe></body>'))
  p.goto('http://127.0.0.1:48731/mock')
  p.evaluate('window.renderFrame=(f,src)=>{f.srcdoc=src};0')
  js=get(root/'adapter.js')
  p.add_script_tag(content=js.replace('location.pathname',"'/423/Review'"))
  p.evaluate('s=>renderFrame(document.querySelector("iframe"),s)',compare.app(out/(n+'.html')).replace('__SAVED__','[]',1))
  z=p.frames[1];p.wait_for_timeout(950)
  def put(k,t):
   a=show(z,n,k);a.click();a.press('Control+Home');p.keyboard.insert_text(t);p.wait_for_timeout(310)
  def both():return readall(z,n)[:2]
  def press(key):p.keyboard.press(key);p.wait_for_timeout(500)
  try:
   show(z,n,'label');assert all(both()),'initial'
   put('label','Label 71. ');put('essay','Essay 71. ');click(z,n,'save');before=both()
   put('label','Label 83. ');put('essay','Essay 83. ');after=both()
   put('chat','Orbit 52.');click(z,n,'send');put('chat','Bright.')
   assert 'Orbit 52.' in locate(z,n,'log').inner_text()
   click(z,n,'history');click(z,n,'restore');p.wait_for_timeout(480);assert both()==before,'restore'
   put('label','Lamp. ');typed=both()
   for i,result in enumerate([before,after,before,typed]):
    press('Control+z' if i<2 else 'Control+Shift+z')
    assert both()==result,(i,[v[:25] for v in both()])
   show(z,n,'chat');assert readall(z,n)[2]=='Bright.'
   assert not errors
   print(n,'ok',flush=True)
  except Exception as e:print(n,str(e)[:170],errors[:3],flush=True)
  p.close()
 b.close()

