from probe import *
def part(p,name):
 return p.locator('#rows button').filter(has_text=re.compile(name,re.I)).first
def eye(p,name):
 return p.get_by_role('button',name=re.compile('(Hide|Show|Reveal) .*'+name+'|'+name+'.*visibility',re.I)).first
def selected(p,name):return name in p.locator('#nameplate, h2#part').inner_text().lower()
def explode(p,on=True):
 s=p.locator('input[type=range]').first
 s.press('End' if on else 'Home')
 p.wait_for_timeout(410)
 assert s.input_value()==(s.get_attribute('max') if on else s.get_attribute('min') or '0')
def sample(p,c,name):
 def toggle():
  eye(p,name).click()
  c.scroll_into_view_if_needed()
  p.wait_for_timeout(350)
 part(p,'case').click()
 toggle()
 c.evaluate("e=>{e.__excluded=e.getContext('2d').getImageData(0,0,e.width,e.height).data}")
 toggle()
 return c.evaluate("""(c,name)=>{
 const w=c.width,h=c.height,d=c.getContext('2d').getImageData(0,0,w,h).data,z=c.__excluded;
 const ok=(x,y)=>{let i=(y*w+x)*4,r=d[i],g=d[i+1],b=d[i+2];
 return d[i+3]>150&&Math.max(Math.abs(r-z[i]),Math.abs(g-z[i+1]),Math.abs(b-z[i+2]),Math.abs(d[i+3]-z[i+3]))>32&&
 (name==='lens'?b>1.28*r&&b>1.045*g&&b>60:r>1.7*g&&r>1.52*b&&r>65)};
 const points=[];
 for(let y=1;y<h-1;y++)for(let x=1;x<w-1;x++)
  if(ok(x,y)&&ok(x-1,y)&&ok(x+1,y)&&ok(x,y-1)&&ok(x,y+1))points.push([(x+.5)/w,(y+.5)/h]);
 return {inner:points.length,pts:points.length>=5?[.1,.3,.5,.7,.9].map(t=>points[Math.floor(points.length*t)]):[]}
 }""",name)
def picking(tab,r,w):
 p=tab()
 c=p.locator('canvas').first
 explode(p)
 for name in ['holder','lens']:
  if name=='lens':
   p.set_viewport_size(dict(width=920 if w==390 else 520,height=850))
   p.wait_for_timeout(470)
  d=r[name]=sample(p,c,name)
  d['selected']=[]
  for u,v in d['pts']:
   part(p,'case').click()
   c.scroll_into_view_if_needed()
   p.wait_for_timeout(100)
   b=c.bounding_box()
   x,y=b['x']+u*b['width'],b['y']+v*b['height']
   if not c.evaluate('(e,pt)=>e===document.elementFromPoint(...pt)',[x,y]):continue
   p.touchscreen.tap(x,y)
   p.wait_for_timeout(180)
   d['selected'].append(p.locator('#nameplate, h2#part').inner_text().lower())
  d['correct']=sum(name in x for x in d['selected'])
  if len(d['selected'])==5:d['success']=d['correct']==5
def controls(tab,r,w):
 p=tab()
 c=p.locator('canvas').first
 def full():return p.evaluate('!!document.fullscreenElement')
 def key(k):
  c.focus()
  p.keyboard.press(k)
  p.wait_for_timeout(430)
 key('Shift+f')
 r['modifier']=not full()
 if full():p.evaluate('document.exitFullscreen()')
 key('f')
 r['enter']=full() and c.evaluate('e=>document.fullscreenElement.contains(e)')
 if full():key('f')
 r['fullscreen']=r['enter'] and not full()
 if full():p.evaluate('document.exitFullscreen()')
 p.close()
 p=tab()
 c=p.locator('canvas').first
 explode(p)
 part(p,'holder').press('Enter')
 r['tree']=selected(p,'holder')
 r['focus']=part(p,'holder').evaluate('e=>e===document.activeElement')
 c.scroll_into_view_if_needed()
 b=c.bounding_box()
 x,y=b['x']+b['width']*.5,b['y']+b['height']*.5
 def shot():
  p.wait_for_timeout(320)
  return c.evaluate('e=>e.toDataURL()')
 before=shot()
 p.mouse.move(x,y)
 p.mouse.down()
 p.mouse.move(x+40,y+12,steps=7)
 p.mouse.up()
 after=shot()
 r['orbit']=r['tree'] and before!=after and selected(p,'holder')
 eye(p,'holder').click()
 r['hidden']=after!=shot()
 explode(p,False)
 btn=eye(p,'holder')
 label=btn.get_attribute('aria-label').lower()
 r['hide']=r['hidden'] and (label.startswith(('show','reveal')) or ('visibility' in label and btn.get_attribute('aria-pressed')=='false'))
def density(b,f):
 with application(b,f,390) as (tab,errors):
  p=tab()
  c=p.locator('canvas').first
  return c.evaluate('e=>[devicePixelRatio,e.clientWidth,e.width]')
if __name__=='__main__':run('prism',[picking,controls])
