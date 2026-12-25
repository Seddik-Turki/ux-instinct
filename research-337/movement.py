from pixels import *
import math
def point(p,cfg,key):
 c=p.locator('canvas:visible').first
 c.evaluate("c=>c.scrollIntoView({block:'center',behavior:'instant'})")
 p.wait_for_timeout(370)
 if key in cfg:return cfg[key]
 d=c.evaluate(measure)
 assert d['center'] and d['center'][2] and d['total']>35,d
 return d['center'][:2]
def run_trial(p,f,r,mode):
 n=f.stem
 cfg=settings(n)
 p.wait_for_timeout(690)
 def snap(k):
  q=coords(p,n)
  r[k]=q
  if k in ['start','arrow','held','cancel','tiny','drop']:
   p.screenshot(path=out/(n+'.'+mode+'.'+k+'.jpg'),quality=78)
  return q
 a=snap('start')
 x,y=point(p,cfg,'target')
 r['point']=[x,y]
 if mode=='pick':
  p.mouse.click(x,y)
  r['focus']=p.evaluate('[document.activeElement.tagName,document.activeElement.id]')
  p.keyboard.press('ArrowRight')
  arrow=snap('arrow')
  r['nudge']=change(a,arrow,1)
  p.keyboard.press('Control+z')
  r['undo']=snap('undoPose')==a and r['nudge']
  p.keyboard.press('Control+Shift+z')
  r['redo']=snap('redoPose')==arrow and r['undo']
  return
 if mode!='cancel':
  b=p.locator('canvas:visible').first.bounding_box()
  j,k=cfg.get('orbit',[int(b['x']+b['width']*.21),int(b['y']+b['height']*.27)])
  p.mouse.move(j,k);p.mouse.down();p.mouse.move(j+90,k+12,steps=13);p.mouse.up()
  p.wait_for_timeout(370)
  pos=point(p,cfg,'turned')
  r['turned']=snap('orbit')==a and math.dist(pos,[x,y])>=5
  r['next']=pos
  x,y=pos
 dx,dy=cfg.get('delta',[-60,16])
 p.mouse.move(x,y);p.mouse.down();p.mouse.move(x+dx,y+dy,steps=10)
 held=snap('held')
 r['moved']=change(a,held,1)
 if mode=='cancel':
  p.keyboard.press('Escape')
  p.mouse.move(x+dx-10,y+dy);p.mouse.up()
  r['restored']=snap('cancel')==a and r['moved']
  return
 if mode=='resize':p.set_viewport_size(dict(width=1120,height=860))
 p.wait_for_timeout(550)
 mid=snap('mid')
 p.mouse.move(x+dx+2,y+dy)
 tiny=snap('tiny')
 p.mouse.up()
 drop=snap('drop')
 r['step']=math.dist(held[1],tiny[1])
 r['kept']=held==mid and tiny==drop and r['moved'] and r['turned']
 p.keyboard.press('Control+z')
 r['undo']=snap('undoPose')==a and change(a,drop,1)
 p.keyboard.press('Control+Shift+z')
 r['redo']=snap('redoPose')==drop and r['undo']
 p.reload(timeout=16000)
 p.wait_for_timeout(610)
 r['persist']=snap('reload')==drop and change(a,drop,1)
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for f in sorted(out.glob('show*.html')):
   if len(sys.argv)>1 and not any(k in f.stem for k in sys.argv[1:]):continue
   for mode in ['pick','cancel','same','resize']:
    dest=f.with_suffix('.'+mode)
    if dest.exists():continue
    with application(b,f,1280) as (tab,errors):
     r=dict(source=matches(f)['output'],errors=errors)
     try:run_trial(tab(),f,r,mode)
     except Exception as e:r['issue']=str(e)[:220] or type(e).__name__
     print(f.stem,mode,{k:v for k,v in r.items() if type(v)!=list and k!='source'},flush=True)
     dest.write_text(json.dumps(r))
     if 'issue' in r:break
  b.close()
