from pathlib import Path
from urllib.parse import urlsplit,unquote
import json,re,sys,time,subprocess,uuid,mimetypes,hashlib,contextlib
from playwright.sync_api import sync_playwright
@contextlib.contextmanager
def server():
 p=subprocess.Popen(['node','server.mjs'],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True)
 try:yield 'http://127.0.0.1:'+str(int(p.stdout.readline().strip()))
 finally:
  p.terminate();p.wait(timeout=8)
def launch(pw):
 return pw.chromium.launch(channel='chrome',args=['--enable-unsafe-swiftshader','--use-angle=swiftshader','--enable-webgl'])
def page(browser,k,origin,w=1120):
 ctx=browser.new_context(viewport=dict(width=w,height=760 if w>600 else 844),accept_downloads=True,has_touch=w<600,service_workers='block')
 root=Path('apps')/dict(editor='editor',viewer='viewer/dist',shop='shop',chat='messages')[k]
 def serve(r):
  u=urlsplit(r.request.url)
  if k=='chat' and r.request.url.startswith(origin+'/'):return r.continue_()
  if u.hostname!='demo.invalid':return r.abort()
  name=unquote(u.path).lstrip('/') or 'index.html'
  f=(root/name).resolve()
  if root.resolve() not in f.parents:return r.abort()
  if name=='lamp.glb':f=Path('lamp.glb')
  if not f.is_file():return r.abort()
  mime={'.js':'application/javascript','.css':'text/css','.html':'text/html; charset=utf-8','.glb':'model/gltf-binary'}.get(f.suffix,mimetypes.guess_type(str(f))[0] or 'application/octet-stream')
  r.fulfill(body=f.read_bytes(),content_type=mime)
 ctx.route('**/*',serve)
 p=ctx.new_page()
 p.set_default_timeout(2400)
 p.set_default_navigation_timeout(20000)
 return p
def load(p,k,url='',script=''):
 if not url:url='https://demo.invalid/'+('#model=/lamp.glb' if k=='viewer' else '')
 p.goto(url,wait_until='domcontentloaded')
 if k=='viewer':
  p.wait_for_function('window.VIEWER?.scene && window.renderer?.info.render.calls>0',timeout=25000)
 elif k=='chat':p.wait_for_function('typeof socket!=="undefined" && socket.connected',timeout=9000)
 elif k=='shop':p.locator('.card-quick-add').first.wait_for(state='attached')
 else:p.locator('article.content').wait_for()
 if script:p.add_script_tag(content=script)
 p.wait_for_timeout(250)
def smoke():
 with sync_playwright() as pw,server() as origin:
  b=launch(pw)
  for k in ['editor','shop','chat','viewer']:
   p=page(b,k,origin)
   p.on('pageerror',lambda e:print('error',str(e)[:130]))
   try:
    load(p,k,origin+'/smoke' if k=='chat' else '')
    print(k,p.title(),p.locator('body').inner_text()[:100],flush=True)
    if k=='viewer':print(p.evaluate('({calls:renderer.info.render.calls,triangles:renderer.info.render.triangles,canvas:renderer.domElement.getBoundingClientRect(),fields:document.querySelectorAll(".dg input").length})'))
    p.screenshot(path='shots/'+k+'-initial.png')
   except Exception as e:print(k,str(e)[:200])
   finally:p.context.close()
  b.close()
if __name__=='__main__':smoke()
