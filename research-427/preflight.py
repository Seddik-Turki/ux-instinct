from probe import *
import compare
folder=root/'preview-checks';folder.mkdir(exist_ok=True)
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge',args=['--disable-accelerated-2d-canvas'])
 for n in sys.argv[1:] or cfg:
  path=folder/(n+'.json')
  if path.exists():continue
  p=b.new_page(viewport=dict(width=1280,height=860))
  p.set_default_timeout(10000)
  errors=[]
  p.on('pageerror',lambda e:errors.append(str(e)[:180]))
  url='http://127.0.0.1:48731/isolated'
  p.route('**/*',lambda rt:rt.fulfill(content_type='text/html',body='<body style="margin:0"><iframe style="border:0;width:100vw;height:100vh" sandbox="allow-scripts allow-forms"></iframe></body>') if rt.request.url==url else rt.abort())
  p.goto(url)
  html=compare.app(out/(n+'.html')).replace('__SAVED__','[]',1)
  p.evaluate('s=>document.querySelector("iframe").srcdoc=s',html)
  z=p.frames[1];p.wait_for_timeout(1100)
  def put(k,t):
   a=show(z,n,k);a.click();a.press('Control+Home');p.keyboard.insert_text(t);p.wait_for_timeout(350)
  def both():return readall(z,n)[:2]
  def press(key):p.keyboard.press(key);p.wait_for_timeout(550)
  data=dict(errors=errors,source=sha(html.encode()))
  try:
   a=show(z,n,'label');data['initial']=all(both())
   put('label','Label 71. ');put('essay','Essay 71. ');click(z,n,'save');before=both()
   put('label','Label 83. ');put('essay','Essay 83. ');after=both()
   put('chat','Orbit 52.');click(z,n,'send');put('chat','Bright.')
   data['sent']='Orbit 52.' in locate(z,n,'log').inner_text()
   if not cfg[n].get('noHistory'):
    click(z,n,'history');click(z,n,'restore');p.wait_for_timeout(480);data['restore']=both()==before
    put('label','Lamp. ');typed=both()
    data['history']=[]
    for i,result in enumerate([before,after,before,typed]):
     press('Control+z' if i<2 else 'Control+Shift+z')
     data['history'].append(both()==result)
   show(z,n,'chat');data['draft']=readall(z,n)[2]=='Bright.'
  except Exception as e:data['issue']=str(e)[:175]
  path.write_text(json.dumps(data));print(n,{k:v for k,v in data.items() if k!='source'},flush=True)
  p.close()
 b.close()
