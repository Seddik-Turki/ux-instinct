from probe import *
def part(p,name):return p.locator('.tree button').filter(has_text=re.compile(name,re.I)).first
def selected(p,name):
 b=part(p,name)
 return name in p.locator('#name,.spec h1').text_content().lower() and b.evaluate("e=>e.getAttribute('aria-pressed')==='true'||e.getAttribute('aria-selected')==='true'||e.classList.contains('active')")
def explode(p):
 c=p.locator('canvas').first
 p.locator('input[type=range]').fill('72')
 p.wait_for_timeout(550)
 assert p.locator('input[type=range]').input_value()=='72'
 return c
def sample(c,name):
 return c.evaluate("""(c,name)=>{
 const w=c.width,h=c.height,d=c.getContext('2d').getImageData(0,0,w,h).data,b=c.getBoundingClientRect();
 const ok=(x,y)=>{const i=(y*w+x)*4,r=d[i],g=d[i+1],u=d[i+2];
 return d[i+3]>175&&(name==='lid'?r>1.85*g&&r>1.55*u&&r>78:r>1.14*g&&g>1.12*u&&r<1.84*g&&r>39&&r<196)};
 const points=[];
 for(let y=2;y<h-2;y++)for(let x=2;x<w-2;x++){
 if(!(ok(x,y)&&ok(x-2,y)&&ok(x+2,y)&&ok(x,y-2)&&ok(x,y+2)))continue;
 let a=b.x+(x+.5)*b.width/w,t=b.y+(y+.5)*b.height/h;
 if(document.elementFromPoint(a,t)===c)points.push([a,t]);}
 return {count:points.length,target:points[Math.floor(points.length*.48)]||null}
 }""",name)
def tap(p,c,name,r):
 r['sample']=point=sample(c,name)
 if point['target'] is None:return
 p.touchscreen.tap(*point['target'])
 p.wait_for_timeout(400)
 r['selected']=p.locator('#name,.spec h1').text_content()
 r['hit']=selected(p,name)
def picking(tab,r,w):
 p=tab()
 c=explode(p)
 part(p,'barrel').click()
 c.scroll_into_view_if_needed()
 b=c.bounding_box()
 x,y=b['x']+.47*b['width'],b['y']+.50*b['height']
 assert c.evaluate('(e,v)=>document.elementFromPoint(...v)===e',[x,y])
 before=c.evaluate("e=>e.toDataURL()")
 p.mouse.move(x,y)
 p.mouse.down()
 p.mouse.move(x+48,y+16,steps=7)
 p.mouse.up()
 p.wait_for_timeout(500)
 r['orbited']=before!=c.evaluate("e=>e.toDataURL()")
 tap(p,c,'lid',r)
 if 'hit' in r:r['success']=r['orbited'] and r['hit']
def track(c):
 c.evaluate("""c=>{
 const ctx=c.getContext('2d'),clear=ctx.clearRect;
 c.pts=[];
 for(const name of ['width','height']){
  const d=Object.getOwnPropertyDescriptor(HTMLCanvasElement.prototype,name)
  Object.defineProperty(c,name,{configurable:true,get(){return d.get.call(this)},set(v){c.pts=[];d.set.call(this,v)}})
 }
 ctx.clearRect=function(){c.pts=[];return clear.apply(this,arguments)};
 for(const k of ['moveTo','lineTo']){
  const direct=ctx[k];
  ctx[k]=function(x,y){c.pts.push([x,y]);return direct.apply(this,arguments)};
  const fn=Path2D.prototype[k];
  Path2D.prototype[k]=function(x,y){c.pts.push([x,y]);return fn.apply(this,arguments)}
 }
 }""")
def bounds(c):
 return c.evaluate("""c=>{
 const pts=c.pts;
 if(pts.length<100)return null;
 const b=c.getBoundingClientRect();
 let edge=[Infinity,Infinity,Infinity,Infinity];
 for(let [x,y] of pts){edge[0]=Math.min(edge[0],x);edge[1]=Math.min(edge[1],y);edge[2]=Math.min(edge[2],b.width-x);edge[3]=Math.min(edge[3],b.height-y)}
 return edge.map(t=>Math.round(t*10)/10)
 }""")
def resize(tab,r,w):
 if w!=1280:return
 p=tab()
 c=explode(p)
 part(p,'barrel').click()
 track(c)
 c.hover()
 p.mouse.wheel(0,-480)
 p.wait_for_timeout(400)
 r['zoomed']=bounds(c)
 p.locator('#fit').click()
 p.wait_for_timeout(660)
 r['wide']=bounds(c)
 p.set_viewport_size(dict(width=520,height=860))
 p.wait_for_timeout(750)
 r['narrow']=bounds(c)
 r['state']=selected(p,'barrel') and p.locator('input[type=range]').input_value()=='72'
 tap(p,c,'knob',r)
 if r['wide'] and r['narrow'] and None not in r['wide']+r['narrow']:
  r['fit']=min(r['wide']+r['narrow'])>=-1
  if not r['fit'] or 'hit' in r:r['success']=r['fit'] and r['state'] and r.get('hit',False)
def fullscreen(tab,r,w):
 if w!=1280:return
 p=tab()
 c=p.locator('canvas').first
 part(p,'lid').click()
 c.focus()
 p.keyboard.press('f')
 p.wait_for_timeout(600)
 r['entered']=c.evaluate('e=>!!document.fullscreenElement?.contains(e)')
 p.keyboard.press('f')
 p.wait_for_timeout(600)
 r['success']=r['entered'] and p.evaluate('!document.fullscreenElement') and selected(p,'lid')

def cancel(tab,r,w):
 p=tab()
 c=p.locator('canvas').first

 part(p,'lid').click()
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
 r.update({'drag':during!=before,'rolled_back':moved==before,'cancel_seen':p.evaluate("logPointer.includes('pointercancel-touch')"),'selection':selected(p,'lid')})
 p.mouse.move(x-35,y-15)
 p.mouse.move(x+55,y+45,steps=4)
 hover=view()
 r['hover_stable']=moved==hover
 r['events']=p.evaluate('logPointer')
 if r['cancel_seen'] and r['drag']:r['success']=r['hover_stable'] and r['selection']

if __name__=='__main__':run('burr',[picking,resize,fullscreen,cancel])
