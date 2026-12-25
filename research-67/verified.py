from harness import *
import time,math
def canvas(p):return p.locator('canvas:visible').first
def click(p,label):
 p.get_by_role('button',name=re.compile(label,re.I)).first.click()
 p.wait_for_timeout(320)
def label(p):return p.locator('output').first.inner_text().strip()
def frame(p):
 c=canvas(p)
 b=c.bounding_box()
 im=Image.open(io.BytesIO(c.screenshot())).convert('RGB')
 rgb=im.split()
 result={}
 for i,name in enumerate(['Ruby','Moss','Indigo']):
  mask=ImageChops.subtract(rgb[i],ImageChops.lighter(rgb[(i+1)%3],rgb[(i+2)%3])).point(lambda v:255 if v>35 else 0)
  # Exclude the browser's canvas focus outline.
  edge=7
  mask.paste(0,(0,0,mask.width,edge))
  mask.paste(0,(0,0,edge,mask.height))
  mask.paste(0,(0,mask.height-edge,mask.width,mask.height))
  mask.paste(0,(mask.width-edge,0,mask.width,mask.height))
  box=mask.getbbox()
  if not box:continue
  x,y,u,v=box
  result[name]=[round(b['x']+(x+u)/2),round(b['y']+(y+v)/2),mask.histogram()[255],u-x,v-y]
 return result
def shift(a,b,key):
 return [b[key][i]-a[key][i] for i in (0,1)]
def orbit(p,r):
 b=canvas(p).bounding_box()
 start=frame(p)
 x,y=b['x']+b['width']*.62,b['y']+b['height']*.10
 p.mouse.move(x,y)
 p.mouse.down()
 p.mouse.move(x+58,y+4,steps=7)
 p.mouse.up()
 p.wait_for_timeout(420)
 end=frame(p)
 r['orbitPixels']=max(math.hypot(*shift(start,end,key)) for key in start if key in end)
 r['orbited']=r['orbitPixels']>5
def move(p,r,stop=None):
 a=r['start']=frame(p)
 x,y=a['Ruby'][:2]
 dx,dy=(24,8) if p.viewport_size['width']<700 else (44,12)
 r['intended']=[dx,dy]
 p.mouse.move(x,y)
 p.mouse.down()
 p.mouse.move(x+dx,y+dy,steps=7)
 p.wait_for_timeout(200)
 if stop is None:p.mouse.up()
 p.wait_for_timeout(180)
 b=r['moved']=frame(p)
 r['coords']=label(p)
 r['selected']='ruby' in r['coords'].lower()
 offset=r['actual']=shift(a,b,'Ruby')
 r['error']=round(math.dist(offset,[dx,dy]),2)
 r['tracked']=r['selected'] and r['error']<=5
 r['drift']=max(math.hypot(*shift(a,b,k)) for k in ['Indigo','Moss'])
 r['isolated']=r['drift']<=2
 if stop:
  if stop=='blur':p.evaluate("window.dispatchEvent(new Event('blur'))")
  else:canvas(p).evaluate("""e=>e.dispatchEvent(new PointerEvent('pointercancel',{bubbles:true,pointerId:1,pointerType:'mouse',isPrimary:true}))""")
  p.wait_for_timeout(240)
  before=frame(p)
  p.mouse.move(x+dx+30,y+dy-17,steps=6)
  p.wait_for_timeout(260)
  after=frame(p)
  p.mouse.up()
  r['after']=label(p)
  r['continuedPixels']=max(math.hypot(*shift(before,after,k)) for k in before if k in after)
  if r['tracked']:r['stopped']=r['continuedPixels']<=2
def basic(tab,r,w):
 p=tab()
 move(p,r)
 click(p,'Reset view')
 r['resetLabel']=label(p)
 r['resetKeepsPosition']=r['tracked'] and r['coords']==r['resetLabel'] and math.hypot(*shift(r['moved'],frame(p),'Ruby'))<=2
def turned(tab,r,w):
 p=tab()
 orbit(p,r)
 p.set_viewport_size(dict(width=540 if w==390 else 910,height=730))
 p.wait_for_timeout(390)
 move(p,r)
def blur(tab,r,w):move(tab(),r,'blur')
def cancel(tab,r,w):move(tab(),r,'cancel')
def focus(tab,r,w):
 p=tab()
 click(p,'^Ruby$')
 start=frame(p)
 r['before']=label(p)
 click(p,'Fit selection')
 p.wait_for_timeout(620)
 b=canvas(p).bounding_box()
 end=frame(p)
 r['fitRatio']=round(end['Ruby'][2]/start['Ruby'][2],2)
 r['fit']=r['fitRatio']>1.2 and all(abs(end['Ruby'][i]-(b[k]+b[d]/2))<.22*b[d] for i,k,d in [(0,'x','width'),(1,'y','height')])
 click(p,'Reset view')
 p.wait_for_timeout(640)
 r['restored']=math.hypot(*shift(start,frame(p),'Ruby'))<=2
 c=canvas(p)
 c.focus()
 fs=lambda:p.evaluate('!!document.fullscreenElement')
 p.keyboard.down('f')
 p.wait_for_timeout(430)
 r['entered']=fs()
 p.keyboard.down('f')
 p.wait_for_timeout(470)
 r['held']=fs()
 p.keyboard.up('f')
 if fs():
  r['exitReachable']=p.evaluate("""()=>[...document.querySelectorAll('button')].some(e=>{let b=e.getBoundingClientRect();return /full|exit/i.test(e.innerText)&&document.fullscreenElement.contains(e)&&e.contains(document.elementFromPoint(b.x+b.width/2,b.y+b.height/2))})""")
  c.focus()
  p.keyboard.press('f')
  p.wait_for_timeout(470)
  r['toggle']=not fs()
tests=[basic,turned,blur,cancel,focus]
def measure(folder,items):
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for key,m,a in items:
   f=folder/f"{key}-{m.split('-')[-1]}-{a}.html"
   dest=f.with_suffix('.checked')
   if dest.exists():continue
   deadline=time.monotonic()+430
   while not f.with_suffix('.json').exists():
    if time.monotonic()>deadline:raise TimeoutError(f)
    time.sleep(3)
   if f.exists():
    print('Checking',f.name,flush=True)
    data=suite(b,f,tests)
    dest.write_text(json.dumps(data,indent=2))
  b.close()
if __name__=='__main__':measure(out,plan)
