from exercise import *
from preview import preview
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for name in cfg:
  f=out/(name+'.html')
  matches(f)
  dest=f.with_suffix('.preview')
  if dest.exists():continue
  errors=[]
  p=b.new_page(viewport=dict(width=1280,height=860),offline=True)
  p.on('pageerror',lambda e:errors.append(str(e)[:145]))
  p.route('**/*',lambda r:r.fulfill(content_type='text/html',body='<html></html>'))
  p.goto('https://trial.invalid/')
  p.set_content('<iframe style="width:610px;height:800px" sandbox="allow-scripts allow-forms"></iframe>')
  frame=p.locator('iframe').first
  frame.evaluate('(f,src)=>f.srcdoc=src',preview(f).replace('__SAVED__','[]'))
  p.wait_for_timeout(1050)
  r=dict(errors=errors)
  try:
   a=values(frame.content_frame,name)
   r['ready']=bool(a[0]) and not a[1]
  except Exception as e:r['issue']=repr(e)[:140]
  print(name,r,flush=True)
  dest.write_text(json.dumps(r))
  p.close()
 b.close()


