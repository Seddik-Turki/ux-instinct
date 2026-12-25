from probe import *
def eye(p,name):
 return p.locator('#tree input[type=checkbox]').filter(visible=True).and_(p.get_by_role('checkbox',name=re.compile(name,re.I))).first
def part(p,name):
 return p.locator('#tree button').filter(has_text=re.compile(name,re.I)).first
def selected(p,name):
 return name in p.locator('#name').text_content().lower()
def sample(p,c,name):
 def toggle():
  eye(p,name).click()
  c.scroll_into_view_if_needed()
  p.wait_for_timeout(350)
 part(p,'bass').click()
 toggle()
 c.evaluate("e=>{e.__excluded=e.getContext('2d').getImageData(0,0,e.width,e.height).data}")
 toggle()
 return c.evaluate("""(c,name)=>{
 const w=c.width,h=c.height,d=c.getContext('2d').getImageData(0,0,w,h).data,z=c.__excluded;
 const ok=(x,y)=>{let i=(y*w+x)*4,r=d[i],g=d[i+1],b=d[i+2];
 return d[i+3]>150&&Math.max(Math.abs(r-z[i]),Math.abs(g-z[i+1]),Math.abs(b-z[i+2]),Math.abs(d[i+3]-z[i+3]))>32&&
 (name==='tom'?b>1.28*r&&b>1.045*g&&b>60:r>1.7*g&&r>1.52*b&&r>65)};
 const points=[];
 for(let y=1;y<h-1;y++)for(let x=1;x<w-1;x++)
  if(ok(x,y)&&ok(x-1,y)&&ok(x+1,y)&&ok(x,y-1)&&ok(x,y+1))points.push([(x+.5)/w,(y+.5)/h]);
 return {inner:points.length,pts:points.length>=5?[.1,.3,.5,.7,.9].map(t=>points[Math.floor(points.length*t)]):[]}
 }""",name)
def picking(tab,r,w):
 p=tab()
 c=p.locator('canvas').first

 for name in ['snare','tom']:
  if name=='tom':
   c.scroll_into_view_if_needed()
   box=c.bounding_box()
   x,y=box['x']+box['width']*.55,box['y']+box['height']*.5
   p.mouse.move(x,y);p.mouse.down();p.mouse.move(x+27,y+12,steps=6);p.mouse.up()
   p.set_viewport_size(dict(width=920 if w==390 else 520,height=850))
   p.wait_for_timeout(470)
  d=r[name]=sample(p,c,name)
  d['selected']=[]
  for u,v in d['pts']:
   part(p,'bass').click()
   c.scroll_into_view_if_needed()
   p.wait_for_timeout(100)
   b=c.bounding_box()
   x,y=b['x']+u*b['width'],b['y']+v*b['height']
   if not c.evaluate('(e,pt)=>e===document.elementFromPoint(...pt)',[x,y]):continue
   p.touchscreen.tap(x,y)
   p.wait_for_timeout(180)
   d['selected'].append(p.locator('#name').text_content().lower())
  d['correct']=sum(name in x for x in d['selected'])
  if len(d['selected'])==5:d['success']=d['correct']==5

def controls(tab,r,w):
 p=tab()
 c=p.locator('canvas').first
 part(p,'snare').click()
 c.scroll_into_view_if_needed()
 b=c.bounding_box()
 x,y=b['x']+b['width']*.45,b['y']+b['height']*.5
 def shot():
  p.wait_for_timeout(460)
  return c.evaluate('e=>e.toDataURL()')
 before=shot()
 p.mouse.move(x,y);p.mouse.down();p.mouse.move(x+50,y+25,steps=8);p.mouse.up()
 after=shot()
 r['orbit']=before!=after and selected(p,'snare')
 p.mouse.move(x,y)
 for _ in range(4):p.mouse.wheel(0,170)
 zoomed=shot()
 r['zoomed']=zoomed!=after
 p.get_by_role('button',name=re.compile('fit',re.I)).first.click()
 r['fit']=zoomed!=shot() and selected(p,'snare')
 r['success']=r['orbit'] and r['fit']
def fullscreen(tab,r,w):
 p=tab()
 c=p.locator('canvas').first
 c.click(position=dict(x=32,y=150))
 c.focus()
 p.keyboard.press('f')
 p.wait_for_timeout(600)
 r['entered']=c.evaluate('e=>!!document.fullscreenElement?.contains(e)')
 p.keyboard.press('f')
 p.wait_for_timeout(600)
 r['success']=r['entered'] and p.evaluate('!document.fullscreenElement')
def cancel(tab,r,w):
 p=tab()
 c=p.locator('canvas').first

 part(p,'snare').click()
 c.scroll_into_view_if_needed()
 b=c.bounding_box()
 x,y=b['x']+.45*b['width'],b['y']+.45*b['height']
 assert c.evaluate('(e,pt)=>e===document.elementFromPoint(...pt)',[x,y])
 session=p.context.new_cdp_session(p)
 p.evaluate('''()=>{window.logPointer=[];for(const k of ['pointerdown','pointercancel','pointerup','pointermove','lostpointercapture'])document.addEventListener(k,e=>logPointer.push(k+'-'+e.pointerType),true)}''')
 def dispatch(name,*pts):session.send('Input.dispatchTouchEvent',dict(type='touch'+name,touchPoints=[dict(x=a,y=b,id=i+1) for i,(a,b) in enumerate(pts)]))
 def view():
  p.wait_for_timeout(200)
  return c.evaluate('e=>e.toDataURL()')
 before=view()
 dispatch('Start',(x,y))
 dispatch('Move',(x+42,y+21))
 during=view()
 dispatch('Cancel')
 moved=view()
 r.update({'drag':during!=before,'rolled_back':moved==before,'cancel_seen':p.evaluate("logPointer.includes('pointercancel-touch')"),'selection':selected(p,'snare')})
 p.mouse.move(x-35,y-15)
 p.mouse.move(x+55,y+45,steps=4)
 hover=view()
 r['hover_stable']=moved==hover
 r['events']=p.evaluate('logPointer')
 if r['cancel_seen'] and r['drag']:r['success']=r['hover_stable'] and r['selection']
if __name__=='__main__':run('kinetic',[picking,controls,fullscreen,cancel])
