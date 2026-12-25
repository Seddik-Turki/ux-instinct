from source import *
from playwright.sync_api import sync_playwright
import html
dest=Path('frames');dest.mkdir(exist_ok=True)
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge',args=['--disable-accelerated-2d-canvas'])
 for r in source():
  for side,a in enumerate(r['apps']):
   for w,h in sizes:
    f=dest/f"{r['id']}-{side}-{w}.jpg"
    if f.with_suffix('.json').exists():continue
    p=b.new_page(viewport=dict(width=w,height=h),offline=True)
    errors=[];p.on('pageerror',lambda e:errors.append(str(e)[:160]))
    markup=('<!doctype html><style>body{margin:0}iframe{display:block;border:none}</style><iframe sandbox="allow-scripts allow-forms" width="'+str(w)+'" height="'+str(h)+'" srcdoc="'+html.escape(a.replace('__SAVED__','[]'),quote=True)+'"></iframe>')
    p.route('**/*',lambda route:route.fulfill(body=markup,content_type='text/html') if route.request.url=='http://127.0.0.1:48731/offline' else route.abort())
    p.goto('http://127.0.0.1:48731/offline',wait_until='domcontentloaded')
    p.wait_for_timeout(1200)
    fr=p.frames[1]
    x=fr.evaluate('[innerWidth,innerHeight,document.documentElement.scrollWidth-innerWidth,document.body.innerText.length]')
    raw=p.screenshot(path=f,quality=87)
    p.close();print(f,x,errors,flush=True)
    f.with_suffix('.json').write_text(json.dumps(dict(image=sha(raw),app=sha(a.encode()),stats=x,errors=errors)))
 b.close()
