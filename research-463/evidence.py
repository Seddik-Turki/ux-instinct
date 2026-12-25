from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"research-449"))
from check import *
base=Path(__file__).resolve().parent/'resize'
base.mkdir(exist_ok=True)
methods={'steady':'Drag · Hold','wheel':'Drag · Scroll down'}
stages=dict(start='Start',drag='Drag',hold='Hold still',pixel='Move one pixel',reverse='Reverse six pixels',escape='Escape',release='Release late',reopen='Reopen')
def collect(b,n,m):
 f=out/(n+'.html');path=base/(n+'.'+m+'.json')
 if path.exists():return
 c=read(root/'calibration'/(n+'.json'))
 spec=grips[n]['first']
 assert spec==c['first']['spec'] and c['source']==matches(f)['output']
 r=dict(source=c['source'],app=n,mode=m,spec=spec)
 with application(b,f,1280) as (tab,errors):
  p=tab();p.wait_for_timeout(800);ready(p,n)
  r['errors']=errors
  p.evaluate("""()=>{window.resizeProbe=[];for(const k of ['pointerdown','pointermove','pointerup','pointercancel','lostpointercapture','wheel','keydown'])window.addEventListener(k,e=>window.resizeProbe.push([k,e.isTrusted,e.clientX,e.clientY,e.buttons,e.key,innerWidth,e.deltaY]),true)}""")
  x,y,dx,dy=spec
  sx,sy=(dx>0)-(dx<0),(dy>0)-(dy<0)
  assert abs(sx)+abs(sy)==1
  def snap(k):
   p.wait_for_timeout(450)
   r[k]=dict(scroll=p.evaluate("scrollY"),angles=angles(p,n),width=p.evaluate('innerWidth'),sha=sha(p.screenshot(path=path.with_suffix('.'+k+'.jpg'),quality=78)))
  p.mouse.move(x,y);snap('start');gesture(p,spec,False);snap('drag')
  if m=='wheel':p.mouse.wheel(0,120)
  snap('hold')
  p.mouse.move(x+dx+sx,y+dy+sy);snap('pixel')
  p.mouse.move(x+dx-5*sx,y+dy-5*sy,steps=6);snap('reverse')
  p.keyboard.press('Escape');snap('escape')
  p.mouse.move(x+dx+2*sx,y+dy+2*sy);p.mouse.up();snap('release')
  r['events']=p.evaluate('window.resizeProbe')
  p.close();p=tab();p.wait_for_timeout(770);ready(p,n);snap('reopen')
  print(n,m,[r[k]['angles'] for k in stages],errors,flush=True)
 path.write_text(json.dumps(r,indent=2))
def load_record(n,m):
 path=base/(n+'.'+m+'.json');r=read(path)
 assert r['source']==matches(out/(n+'.html'))['output'] and r['mode']==m and r['app']==n and not r['errors']
 assert r['spec']==grips[n]['first']
 for k in stages:assert sha(path.with_suffix('.'+k+'.jpg').read_bytes())==r[k]['sha']
 assert r['hold']['width']==1280
 ev=r['events']
 assert all(any(e[0]==key and e[1] for e in ev) for key in ['pointerdown','keydown','pointerup'])
 return r
def grade(n,m):
 r=load_record(n,m)
 i=cfg[n].get('idx',0)
 a=[r[k]['angles'] for k in stages]
 start,drag,hold,pixel,reverse,esc,late,reopen=[v[i] for v in a]
 drift=max(abs(hold-drag),abs(pixel-drag))
 cancelled=hold==pixel==reverse==start
 return dict(app=n,arm=n.split('-')[-1],method=m,moved=abs(drag-start)>2,drift=round(drift,3),snapback=cancelled,jump=not cancelled and drift>3,responsive=reverse!=pixel,other=all(v[1-i]==a[0][1-i] for v in a),escape=esc==start,clean=all(v==a[0] for v in a[5:]))
def pair(f,broken):
 res={}
 for m in methods:
  if not broken:r=load_record(f.stem,m)
  for k in stages:
   key=m+'.'+k
   if broken:res[key]=None,'The app did not start in this test.'
   else:
    x,y=r[k]['angles']
    res[key]=base/(f.stem+'.'+key+'.jpg'),f"Scroll {r[k]['scroll']} px · First {x:g}° · Second {y:g}°"
 return res
def options():
 return ''.join('<optgroup label="'+title+'">'+''.join('<option value="'+m+'.'+step+'">'+label+'</option>' for step,label in stages.items())+'</optgroup>' for m,title in methods.items())
if __name__=='__main__':
 with browser() as b:
  for n in sys.argv[1:] or cfg:
   for m in methods:collect(b,n,m)

