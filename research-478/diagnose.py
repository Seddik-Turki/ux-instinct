from pathlib import Path
import sys
lab=Path(__file__).resolve().parent
sys.path.insert(0,str(lab.parent/'research-475'))
from check import *
n='show2-sol-control'
f=out/(n+'.html')
def inspect(b,name,source,grip=None):
 d=lab/name;d.mkdir(exist_ok=True)
 path=d/f.name;path.write_text(source,encoding='utf8')
 meta=matches(f);meta.update(parent=meta['output'],output=sha(path.read_bytes()))
 path.with_suffix('.json').write_text(json.dumps(meta))
 with application(b,path,1280) as (tab,errors):
  p=tab();p.wait_for_timeout(1200)
  r=dict(errors=errors,diagnostic=p.evaluate('window.fault'),sizes=p.evaluate('''()=>Array.from(document.querySelectorAll('canvas'),c=>[c.id,c.width,c.height,c.clientWidth,c.clientHeight,c.getBoundingClientRect().x,c.getBoundingClientRect().y])'''))
  r['image']=sha(p.screenshot(path=d/'before.jpg',quality=80))
  a,c=r['sizes'][:2] if len(r['sizes'])>1 else [None,None]
  if grip==True:grip=[round(a[5]+(144-c[5])*a[3]/c[3]),round(a[6]+(308-c[6])*a[4]/c[4]),22,0]
  if grip:
   r['grip']=grip;r['before']=angles(p,n);gesture(p,grip);p.wait_for_timeout(710)
   r['after']=angles(p,n);r['next']=sha(p.screenshot(path=d/'after.jpg',quality=80))
  (d/'trace.json').write_text(json.dumps(r,indent=2))
  print(name,r['diagnostic'],r['sizes'],grip,r.get('before'),r.get('after'),errors)
if __name__=='__main__':
 s=get(f);a='} catch {\n  drawingCanvas = canvas.cloneNode(false);'
 assert s.count(a)==1
 diag=s.replace(a,a.replace('catch {','catch (e){window.fault=String(e).slice(0,220);'))
 with browser() as b:
  inspect(b,'log',diag,True)
  inspect(b,'aligned',s.replace('canvas.after(drawingCanvas);','drawingCanvas.style.width="100%";drawingCanvas.style.height="100%";canvas.after(drawingCanvas);'),read(lab/'log/trace.json')['grip'])

