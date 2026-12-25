from probe import *
def info(p):
 return p.evaluate("""()=>['name','x','z','rotation'].map(id=>{let e=document.getElementById(id) || (id==='rotation'?document.querySelector('input#angle,input[aria-label*=rotation i]'):null);return e?(e.value??e.textContent):null})""")
def red(p):
 return p.locator('canvas').first.evaluate("""c=>{
 let g=c.getContext('2d'),w=c.width,h=c.height,A=g.getImageData(0,0,w,h).data,b=c.getBoundingClientRect(),points=[],x=0,y=0
 for(let j=0;j<h;j+=2) for(let i=0;i<w;i+=2){
 let t=(j*w+i)*4;if(A[t]>72&&A[t]>1.65*A[t+1]&&A[t]>1.5*A[t+2]){points.push([i,j]);x+=i;y+=j}}
 if(!points.length) throw Error('red object unavailable')
 x/=points.length;y/=points.length;let d=([i,j])=>(i-x)**2+(j-y)**2,[i,j]=points.reduce((a,b)=>d(a)<d(b)?a:b)
 return [b.x+i*b.width/w,b.y+j*b.height/h]}""")
def image(p):return p.locator('canvas').first.evaluate('c=>c.toDataURL()')
def camera(tab,r,w):
 p=tab()
 c=p.locator('canvas').first
 x,y=red(p)
 p.mouse.click(x,y)
 r['initial']=info(p)
 c.press('ArrowRight')
 c.press(']')
 r['placed']=info(p)
 p.wait_for_timeout(250)
 reference=image(p)
 rect=c.bounding_box()
 x,y=rect['x']+rect['width']*.3,rect['y']+rect['height']*.35
 orbit=p.locator('[data-mode=orbit]:visible')
 if orbit.count():orbit.first.click()
 else:x,y=rect['x']+rect['width']*.18,rect['y']+rect['height']*.28
 p.mouse.move(x,y)
 p.mouse.down()
 p.mouse.move(x+62,y+13,steps=6)
 p.mouse.up()
 p.wait_for_timeout(280)
 r['orbit']=info(p)
 r['changed']=reference!=image(p)
 reset=p.locator('#home:visible').first
 if not reset.count():
  r['resetAvailable']=False
  return
 reset.click()
 p.wait_for_timeout(500)
 r['after']=info(p)
 r['samePixels']=reference==image(p)
def interrupt(tab,r,w,kind):
 p=tab()
 c=p.locator('canvas').first
 c.evaluate("""c=>c.addEventListener('pointerdown',e=>window.lastPid=e.pointerId,true)""")
 x,y=red(p)
 p.mouse.move(x,y)
 p.mouse.down()
 r['start']=info(p)
 p.mouse.move(x+26,y+4,steps=5)
 p.wait_for_timeout(100)
 r['dragged']=info(p)
 if kind=='release':p.mouse.up()
 if kind=='blur':p.evaluate("window.dispatchEvent(new Event('blur'))")
 if kind=='cancel':c.evaluate("e=>e.dispatchEvent(new PointerEvent('pointercancel',{pointerId:window.lastPid,pointerType:'mouse',bubbles:true}))")
 if kind=='lost':c.evaluate("e=>{if(!e.hasPointerCapture(window.lastPid))throw Error('no capture');e.releasePointerCapture(window.lastPid)}")
 p.wait_for_timeout(120)
 r['stop']=info(p)
 p.mouse.move(x+65,y+26,steps=6)
 p.wait_for_timeout(100)
 r['end']=info(p)
 if kind!='release':p.mouse.up()
 if not r['start'][0] or 'chair' not in r['start'][0].lower() or r['start']==r['dragged']:r['unclear']='No confirmed chair drag'
 else:r['stable']=r['stop']==r['end']
def release(tab,r,w):interrupt(tab,r,w,'release')
def blur(tab,r,w):interrupt(tab,r,w,'blur')
def cancel(tab,r,w):interrupt(tab,r,w,'cancel')
def lost(tab,r,w):interrupt(tab,r,w,'lost')
if __name__=='__main__':run('stage',[camera,release,blur,cancel,lost])

