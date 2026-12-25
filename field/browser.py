"""Serve the real production assets from disk in Chrome. No external requests."""
from pathlib import Path
import json,re,sys,mimetypes,traceback
from urllib.parse import urlsplit,unquote
from playwright.sync_api import sync_playwright
base='https://desk.invalid/tasks'
def open_app(b,tag,width=1360,dark=False):
 root=(Path('dashboard')/('dist-'+tag)).resolve()
 assert (root/'index.html').exists(),tag
 ctx=b.new_context(viewport={'width':width,'height':900 if width>650 else 844},color_scheme='dark' if dark else 'light',service_workers='block',reduced_motion='reduce',has_touch=width<650)
 def serve(r):
  url=urlsplit(r.request.url)
  if url.hostname=='fonts.googleapis.com':return r.fulfill(body="@font-face{font-family:Inter;font-weight:100 900;src:url('https://desk.invalid/inter.woff2') format('woff2')}",content_type='text/css')
  if url.path=='/inter.woff2':return r.fulfill(body=Path('hosts/inter.woff2').read_bytes(),headers={'Access-Control-Allow-Origin':'*'},content_type='font/woff2')
  if url.hostname!='desk.invalid':return r.abort()
  f=(root/unquote(url.path).lstrip('/')).resolve()
  if root not in f.parents:return r.abort()
  if not f.is_file():f=root/'index.html'
  typ={'.js':'application/javascript','.css':'text/css','.html':'text/html'}.get(f.suffix,mimetypes.guess_type(str(f))[0] or 'application/octet-stream')
  r.fulfill(body=f.read_bytes(),content_type=typ)
 ctx.route('**/*',serve)
 p=ctx.new_page()
 p.set_default_timeout(2900)
 p.set_default_navigation_timeout(15000)
 return p
def inspect(b,tag):
 p=open_app(b,tag)
 p.on('pageerror',lambda e:print('error',str(e)[:200]))
 p.goto(base)
 p.wait_for_timeout(1500)
 print(p.locator('body').inner_text()[:650])
 print(p.locator('input').evaluate_all('els=>els.map(e=>e.placeholder)'))
 p.screenshot(path='artifacts/'+tag+'/first.png')
 p.context.close()
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='chrome')
  for tag in sys.argv[1:]:inspect(b,tag)
  b.close()

