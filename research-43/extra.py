"""Synthetic top-level pages with native local state and no network."""
from lab import *
@contextmanager
def application(b,f,w):
 data=f.read_bytes()
 assert hashlib.sha256(data).hexdigest()==json.loads(f.with_suffix('.json').read_text())['output']
 html=data.decode()
 wrap(html)
 ctx=b.new_context(offline=True,service_workers='block',has_touch=True,viewport=dict(width=w,height=860))
 try:
  url='https://trial.invalid/'
  headers={'Content-Security-Policy':"default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; img-src data: blob:; font-src data:; base-uri 'none'; form-action 'none'"}
  ctx.route('**/*',lambda r:r.fulfill(body=html,content_type='text/html',headers=headers) if r.request.url==url else r.abort())
  errors=[]
  def tab():
   p=ctx.new_page()
   p.on('pageerror',lambda e:errors.append(str(e)[:140]))
   p.set_default_timeout(3500)
   p.goto(url)
   p.wait_for_timeout(200)
   return p
  yield tab,errors
 finally:ctx.close()
def run_suite(name,func):
 import sys
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for f in sorted(out.glob(name+'-*.html')):
   if len(sys.argv)>1 and not any(s in f.stem for s in sys.argv[1:]):continue
   results={}
   for w in [390,1280]:
    r=results[w]={}
    try:
     with application(b,f,w) as (tab,errors):
      r['errors']=errors
      func(tab,r)
    except Exception as e:r['inconclusive']=str(e)[:220]
    print(f.stem,w,r,flush=True)
   (root/(f.stem+'-supplement.json')).write_text(json.dumps(results,indent=2))
  b.close()


