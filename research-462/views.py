from common import *
dest=root/'views';dest.mkdir(exist_ok=True)
def contact(b,name,files,w,columns):
 p=b.new_page(viewport=dict(width=w*columns,height=round(w*860/1280)*((len(files)+columns-1)//columns)),offline=True)
 path=dest/(name+'.html')
 path.write_text('<style>body{margin:0} img{vertical-align:top}</style>'+''.join(f'<img src="{f.as_uri()}" width={w} height={round(w*860/1280)}>' for f in files))
 p.goto(path.as_uri());assert p.evaluate('Array.from(document.images).every(x=>x.naturalWidth==1280)')
 p.screenshot(path=dest/(name+'.jpg'),quality=89);p.close()
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for n in sys.argv[1:]:
  if not (root/'survey'/(n+'.1280.jpg')).exists():continue
  contact(b,n,[root/'survey'/(n+'.1280.jpg')],768,1)
  if (root/'wheels'/(n+'.focus.json')).exists():
   contact(b,n+'.wheel',[root/'wheels'/(n+'.'+mode+'.'+step+'.jpg') for mode in ['hover','focus'] for step in ['still','in2','after']],320,3)
 b.close()
