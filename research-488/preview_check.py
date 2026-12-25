from check import *
import render449
from playwright.sync_api import sync_playwright
folder=root/'preview-checks';folder.mkdir(exist_ok=True)
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for n in sys.argv[1:] or cfg:
  f=out/(n+'.html');g=folder/(n+'.json')
  if g.exists():continue
  code=render449.app(f).replace('__SAVED__','[]',1)
  r=dict(source=matches(f)['output'],preview=sha(code.encode()),errors=[])
  p=b.new_page(viewport={'width':1280,'height':860},offline=True)
  p.on('pageerror',lambda e:r['errors'].append(e.stack[:540]))
  p.set_default_timeout(7000)
  try:
   import html
   markup=('<!doctype html><meta charset=utf-8><style>*{margin:0;border:none}</style><iframe sandbox="allow-scripts" width=1280 height=860 srcdoc="'+html.escape(code,quote=True)+'"></iframe>')
   p.route('**/*',lambda r:r.fulfill(body=markup,content_type='text/html') if r.request.url=='http://127.0.0.1:48731/smoke' else r.abort())
   p.goto('http://127.0.0.1:48731/smoke')
   p.wait_for_timeout(940)
   z=p.locator('iframe').element_handle().content_frame()
   r['angles']=angles(z,n)
   for k in fields:
    t=show(z,n,k)
    t.click();t.press('Control+Home');p.keyboard.insert_text('Inspect 47. ');p.wait_for_timeout(400)
    r[k]='Inspect 47.' in val(t)
   r['image']=sha(p.screenshot(path=g.with_suffix('.jpg'),quality=75))
  except Exception as e:
   r['issue']=str(e)[:690]
   p.screenshot(path=g.with_suffix('.error.jpg'),quality=75)
  p.close()
  print(n,r.get('issue'),r['errors'][:1],[r.get(k) for k in fields],flush=True)
  g.with_suffix('.issue' if 'issue' in r else '.json').write_text(json.dumps(r))
 b.close()







