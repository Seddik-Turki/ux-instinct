from jobs import *
from playwright.sync_api import sync_playwright
import html
dest=Path('frames');dest.mkdir(exist_ok=True)
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge',args=['--disable-accelerated-2d-canvas'])
 for n,run,model,arm,file,r in jobs():
  if not r['valid']:continue
  if all((dest/f'{n}-{file.stem}-{w}.json').exists() for w,h in sizes):continue
  try:a=render(file)
  except AssertionError:
   print('Inspect preview compatibility',n,file.name,flush=True)
   continue
  for w,h in sizes:
   f=dest/f"{n}-{file.stem}-{w}.jpg"
   if f.with_suffix('.json').exists():continue
   p=b.new_page(viewport=dict(width=w,height=h),offline=True)
   errors=[];p.on('pageerror',lambda e:errors.append(str(e)[:160]))
   markup=('<!doctype html><meta charset=utf-8><style>body{margin:0}iframe{display:block;border:none}</style><iframe sandbox="allow-scripts allow-forms" width="'+str(w)+'" height="'+str(h)+'" srcdoc="'+html.escape(a.replace('__SAVED__','[]'),quote=True)+'"></iframe>')
   p.route('**/*',lambda route:route.fulfill(body=markup,content_type='text/html; charset=utf-8') if route.request.url=='http://127.0.0.1:48731/offline' else route.abort())
   p.goto('http://127.0.0.1:48731/offline',wait_until='domcontentloaded')
   p.wait_for_timeout(1200)
   fr=p.frames[1]
   assert fr.evaluate('document.characterSet')=='UTF-8'
   x=fr.evaluate('[innerWidth,innerHeight,document.documentElement.scrollWidth-innerWidth,document.body.innerText.length]')
   geom=fr.evaluate((here.parent/'research-504/visible.js').read_text())
   controls=fr.evaluate("()=>[...document.querySelectorAll('textarea,input:not([type=hidden]),[contenteditable=true],button,[role=button]')].map(e=>[e.tagName,e.type,e.id,e.className,e.getAttribute('aria-label'),e.getAttribute('placeholder'),!!e.getClientRects().length])")
   raw=p.screenshot(path=f,quality=87)
   p.close();print(f,x,errors,flush=True)
   f.with_suffix('.json').write_text(json.dumps(dict(encoding='UTF-8',image=sha(raw),app=sha(a.encode()),stats=x,errors=errors,geom=geom,controls=controls)))
 b.close()
