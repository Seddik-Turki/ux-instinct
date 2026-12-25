from test import *
from PIL import ImageChops
import base64
probe="""color=>{
 const c=CanvasRenderingContext2D.prototype,draw=c.fillText
 window.masks=new Map
 c.fillText=function(...args){
  if(!this.canvas.isConnected)return draw.call(this,...args)
  const tag=String(args[0]),m=document.createElement('canvas')
  m.width=this.canvas.width;m.height=this.canvas.height
  const ctx=m.getContext('2d')
  for(let k of ['font','textBaseline','textAlign','direction','letterSpacing','wordSpacing','fontKerning','globalAlpha'])ctx[k]=this[k]
  ctx.setTransform(this.getTransform())
  ctx.fillStyle='white';draw.call(ctx,...args)
  window.masks.set(tag,m)
  this.save();this.fillStyle=color;draw.call(this,...args);this.restore()
 }
}"""
def shot(tab,color):
 p=tab()
 p.add_init_script('('+probe+')('+json.dumps(color)+')')
 p.reload()
 p.wait_for_timeout(1100)
 data=p.evaluate("""()=>[document.querySelector('canvas').toDataURL(),[...masks].map(([k,m])=>[k,m.toDataURL()])]""")
 p.close()
 def decode(data):return Image.open(io.BytesIO(base64.b64decode(data.split(',')[1]))).convert('RGBA')
 return decode(data[0]),{k:decode(s).getchannel('A') for k,s in data[1]}
def measure(tab):
 a,m=shot(tab,'black')
 if not m:return []
 b,n=shot(tab,'white')
 c,l=shot(tab,'black')
 if a.size!=b.size or a.size!=c.size:return None
 delta=ImageChops.difference(a.convert('RGB'),b.convert('RGB')).convert('L')
 noise=ImageChops.difference(a.convert('RGB'),c.convert('RGB')).convert('L')
 rows=[]
 for label,img in m.items():
  if label not in n or label not in l or img.size!=a.size or ImageChops.difference(img,n[label]).getbbox() or ImageChops.difference(img,l[label]).getbbox():continue
  mask=img.point(lambda x:255 if x>=60 else 0)
  total=mask.histogram()[-1]
  if total<8:continue
  if ImageChops.multiply(noise,mask).getbbox():continue
  missing=ImageChops.multiply(mask,delta.point(lambda x:255 if x<12 else 0)).histogram()[-1]
  rows.append([label,total,missing])
 return rows
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in sorted(out.glob('show*.html')):
  if len(sys.argv)>1 and sys.argv[1] not in f.stem:continue
  if not f.with_suffix('.390').exists():continue
  matches(f)
  for w in [390,1280]:
   dst=f.with_suffix('.ink'+str(w))
   if dst.exists():continue
   with application(b,f,w) as (tab,errors):
    r=dict(source=sha(f.read_bytes()),errors=errors)
    try:r['rows']=measure(tab)
    except Exception as ex:r['issue']=repr(ex)[:150]
    dst.write_text(json.dumps(r))
    print(f.stem,w,r.get('rows'),r.get('issue'),flush=True)
 b.close()
