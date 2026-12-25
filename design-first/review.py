from pathlib import Path as P
import json,re,hashlib
from playwright.sync_api import sync_playwright
out=P('patched')
def load(p,shim=False):
 s=p.read_text(encoding='utf-8-sig')
 csp="""<meta charset="utf-8"><meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; img-src data: blob:; font-src data:; form-action 'none'; base-uri 'none'">"""
 if shim:csp+='<script>'+P('../field24/offline.js').read_text(encoding='utf8')+'</script>'
 tag=re.search('<head[^>]*>',s,re.I)
 return s[:tag.end()]+csp+s[tag.end():] if tag else '<!doctype html>'+csp+re.sub(r'<!doctype html>','',s,flags=re.I)
def screen(b,f,w,h):
 c=b.new_context(viewport={'width':w,'height':h},service_workers='block')
 url='http://127.0.0.1:8999/'
 doc=load(f)
 c.route('**/*',lambda r:r.fulfill(status=200,content_type='text/html; charset=utf-8',body=doc) if r.request.url==url else r.abort())
 p=c.new_page()
 err=[]
 p.on('pageerror',lambda e:err.append(str(e)[:100]))
 p.on('dialog',lambda d:d.dismiss())
 p.goto(url);p.wait_for_timeout(500)
 rects=p.evaluate("""()=>Array.from(document.querySelectorAll('header,main,nav,aside,button,input,textarea,select,canvas,svg,[contenteditable],a,[role=button]')).filter(e=>e.getClientRects().length).map(e=>[e.tagName,...['x','y','width','height'].map(k=>Math.round(e.getBoundingClientRect()[k]))])""")
 overflow=p.evaluate("document.documentElement.scrollWidth-innerWidth")
 data=p.screenshot(path=str(out/(f.stem+'-'+str(w)+'.png')),animations='disabled')
 c.close()
 return dict(hash=hashlib.sha256(data).hexdigest(),bounds=rects,overflow=overflow,errors=err)
def audit():
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  report={}
  for meta in out.glob('*.json'):
   key=meta.stem
   a=out/(key+'-before.html');z=out/(key+'.html')
   if not a.exists() or not a.stat().st_size or not z.exists():continue
   for w,h in [(1280,800),(390,844)]:
    x,y=[screen(b,f,w,h) for f in (a,z)]
    name=key+'-'+str(w)
    report[name]=dict(same_image=x['hash']==y['hash'],same_bounds=x['bounds']==y['bounds'],before=x,after=y)
    print(name,x['hash']==y['hash'],x['bounds']==y['bounds'],x['overflow'],y['overflow'],x['errors'],y['errors'],flush=True)
  P('audit.json').write_text(json.dumps(report,indent=2))
  b.close()
if __name__=='__main__':audit()


