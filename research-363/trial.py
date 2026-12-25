from pathlib import Path
import sys
sys.path.insert(0,str(Path('../research-359').resolve()))
from rotate import *
from check import angles
cases={'astra':[
 ('drag.prev=planeVector(p,drag);\n    hover','''drag.prev=planeVector(p,drag);
    if(Math.abs(view.ray(...p).d[0])<.12){
      const a=view.project([-1,0,centers[hit.i]]),b=view.project([1,0,centers[hit.i]]);
      const dx=b[0]-a[0],dy=b[1]-a[1],len=Math.hypot(dx,dy);
      if(len>1)drag.normal=[dy/len,-dx/len];
    }
    hover'''),
 ('const next=planeVector(p,d);','''if(d.normal){
    d.total+=((p[0]-d.last[0])*d.normal[0]+(p[1]-d.last[1])*d.normal[1]) / Math.max(48,view.scale*.8);
    angles[d.i]=d.before+d.total/D;
    d.last=p;refresh();updateTip(p);return;
  }
  const next=planeVector(p,d);''')],
 'sol':[
 ('pointerEdit.vector = width && height ? rotationPoint(pointerEdit, pointerEdit.x, pointerEdit.y) : null;', '''const edit=pointerEdit;
      if(edit.vector && width && height) {
        const c=camera(),rect=canvas.getBoundingClientRect();
        const point=project([edit.plane, edit.vector[0], centers[edit.index]+edit.vector[1]],c);
        edit.offset=[rect.left+point[0]-edit.x,rect.top+point[1]-edit.y];
      }else edit.vector=null;'''),
 ('const next = rotationPoint(edit, x, y);','const next = rotationPoint(edit, x+(edit.offset?.[0]||0), y+(edit.offset?.[1]||0));')]}
def setupcase(model,variant):
 n='show1-'+model+'-nudge'
 src=out/(n+'.html')
 s=get(src)
 md=matches(src)
 if variant=='fix':
  for a,b in cases[model]:
   assert s.count(a)==1,a
   s=s.replace(a,b)
 target=Path(('fresh-' if model=='sol' else '')+model+'-'+variant+'.html')
 target.write_bytes(s.encode())
 r={'output':sha(target.read_bytes()),'source':md['output'],'model':md['model']}
 target.with_suffix('.json').write_text(json.dumps(r))
 return target,n,r
def gesture(tab,n,model,param,tag=None,cancel=False):
 p=tab();p.wait_for_timeout(750)
 c=cfg[n]
 trace={}
 def snap(k):
  p.wait_for_timeout(200)
  trace[k]=angles(out/(n+'.html'),dict(inputs=p.locator('input:visible').evaluate_all("es=>es.map(e=>[e.id,e.type,e.value])"),degrees=re.findall(r'[-−+]?\d+(?:[.,]\d+)?\s*°',p.locator('body').inner_text())))
  if tag:p.screenshot(path=tag+'.'+k+'.jpg',quality=85)
 if model=='astra':
  x,y=c['orbitFrom'];p.mouse.move(x,y);p.mouse.down();p.mouse.move(x+64,y-18,steps=15);p.mouse.up()
  p.wait_for_timeout(900)
  x,y=param,295
  snap('start')
  p.mouse.move(x,y);p.mouse.down();snap('grab')
  p.mouse.move(x+43,y-26,steps=12);snap('turn')
  if cancel:p.keyboard.press('Escape')
  else:
   p.mouse.move(x+29,y-4,steps=6)
   p.mouse.move(x,y,steps=12)
 else:
  top(p,n);snap('start')
  p.mouse.move(*c['grip']);p.mouse.down()
  for j in range(1,17):
   q=stroke(c['pivot'],c['grip'],j*2);p.mouse.move(*q)
  snap('grab')
  p.set_viewport_size(dict(width=param,height=860));p.wait_for_timeout(510)
  p.mouse.move(q[0]+2,q[1]);snap('turn')
  if cancel:p.keyboard.press('Escape')
 p.mouse.up();snap('drop')
 if model=='sol' and not cancel:
  p.keyboard.press('Control+z');snap('undo')
  p.keyboard.press('Control+Shift+z');snap('redo')
 p.close()
 return trace
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for model,points in [('astra',[522,490,550,460]),('sol',[1120,1080,1160,1200])]:
   for variant in ['raw','fix']:
    f,n,r=setupcase(model,variant)
    for i,x in enumerate(points+[points[0]]):
     with application(b,f,1280) as (tab,errors):
      tr=gesture(tab,n,model,x,None if i else f.stem,i==len(points))
      print(f.stem,x,[a[0] for a in tr.values()],errors,flush=True)
      r['cancel' if i==len(points) else str(x)]=tr
      r['errors']=errors
      f.with_suffix('.json').write_text(json.dumps(r,indent=2))
  b.close()
