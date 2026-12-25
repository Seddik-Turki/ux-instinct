import sys,io,html
from pathlib import Path
sys.path.insert(0,str(Path('../research-518').resolve()))
from jobs import *
from PIL import Image
from playwright.sync_api import sync_playwright
from collections import Counter
out=Path('samples');out.mkdir(exist_ok=True)
script=Path('sample.js').read_text()
def lum(c):
 def linear(v):
  s=v/255
  return s/12.92 if s<=.04045 else ((s+.055)/1.055)**2.4
 return sum(linear(v)*k for v,k in zip(c,[.2126,.7152,.0722]))
def ratio(a,b):
 lo,hi=sorted([lum(a),lum(b)])
 return (hi+.05)/(lo+.05)
def probe(p,fr):
 rows=fr.evaluate(script)
 def image():return Image.open(io.BytesIO(p.screenshot())).convert('RGB')
 before=image()
 tag=fr.add_style_tag(content='*{transition:none!important;-webkit-text-fill-color:transparent!important}')
 fr.evaluate("()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(()=>r(true))))")
 p.wait_for_timeout(200)
 bg=image()
 tag.evaluate('e=>e.remove()')
 for row in rows:
  r=row['rect']
  pixels=[y for x,y in zip(before.crop(r).getdata(),bg.crop(r).getdata()) if max(abs(a-b) for a,b in zip(x,y))>15]
  if len(pixels)<12:continue
  color,count=Counter(pixels).most_common(1)[0]
  if count<.97*len(pixels):continue
  row.update(bg=color,ratio=ratio(row['color'],color))
 return rows,before
def pages(b,n,f,w,h):
 name=str(n)+'-'+f.stem
 a=render(f);assert sha(a.encode())==read(here/'frames'/(name+'-'+str(w)+'.json'))['app']
 p=b.new_page(viewport=dict(width=w,height=h),offline=True)
 p.set_default_timeout(120000)
 url='http://127.0.0.1:48731/offline'
 markup='<meta charset=utf-8><style>body{margin:0}iframe{border:none;width:100vw;height:100vh}</style><iframe sandbox="allow-scripts allow-forms" srcdoc="'+html.escape(a.replace('__SAVED__','[]'),quote=True)+'"></iframe>'
 p.route('**/*',lambda t:t.fulfill(body=markup,content_type='text/html; charset=utf-8') if t.request.url==url else t.abort())
 p.goto(url,wait_until='domcontentloaded')
 fr=p.locator('iframe').first.element_handle().content_frame()
 fr.wait_for_function("document.body&&document.body.innerText.trim().length>25")
 fr.evaluate('async()=>await document.fonts.ready')
 p.wait_for_timeout(470)
 return p,fr
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for n,run,m,arm,f,r in jobs():
   for w,h in [(390,844),(1280,860)]:
    k=f'{n}-{f.stem}-{w}';path=out/(k+'.json')
    if not path.exists() or any('ratio' in x for x in read(path)['rows']):continue
    (out/(k+'.initial')).write_bytes(path.read_bytes())
    p,fr=pages(b,n,f,w,h)
    rows,img=probe(p,fr)
    low=[x for x in rows if x.get('ratio',100)<3]
    if low:img.save(out/(k+'.png'))
    path.write_text(json.dumps(dict(source=r['output'],rows=rows)))
    print(k,len(rows),len(low),sum(x['action'] for x in low),flush=True)
    p.close()
  b.close()

