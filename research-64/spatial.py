from harness import *
def canvas(p):return p.locator('canvas:visible').first
def active(p):
 return p.evaluate("""()=>[...document.querySelectorAll('output,footer button[aria-pressed=true],footer button[aria-selected=true],footer .active,footer button[aria-current=true]')].map(e=>e.textContent.trim()).join(' ')""")
def dial(p):
 c=canvas(p)
 rect=c.bounding_box()
 im=Image.open(io.BytesIO(c.screenshot())).convert('RGB')
 px=im.load()
 pts=[(x,y) for y in range(0,im.height,2) for x in range(0,im.width,2) if (col:=px[x,y])[0]>105 and col[0]>1.6*col[1] and col[0]>1.55*col[2] and col[1]<col[2]*1.8+18]
 if len(pts)<4:raise ValueError('Red dial not resolved')
 xs,ys=zip(*pts)
 mx=sorted(xs)[len(xs)//2]
 my=sorted(ys)[len(ys)//2]
 x,y=min(pts,key=lambda a:(a[0]-mx)**2+(a[1]-my)**2)
 return [round(x+rect['x']),round(y+rect['y']),4*len(pts),min(xs),min(ys),max(xs),max(ys)]
def button(p,selector,pattern):
 e=p.locator(selector+':visible').first
 if e.count():return e
 return p.get_by_role('button',name=re.compile(pattern,re.I)).first
def part(p,name):
 p.get_by_role('button',name=re.compile('^'+name+'$',re.I)).first.click()
 p.wait_for_timeout(230)
def spread(p):
 s=p.locator('input[type=range]').first
 s.evaluate("""e=>{e.value=Number(e.min)+.68*(Number(e.max)-Number(e.min));for(let k of ['input','change'])e.dispatchEvent(new Event(k,{bubbles:true}))}""")
 p.wait_for_timeout(650)
 return s.input_value()
def pick(tab,r,w):
 p=tab()
 for label in ['whole','spread','resized']:
  if label=='spread':r['amount']=spread(p)
  if label=='resized':
   p.set_viewport_size(dict(width=660 if w==1280 else 470,height=715))
   p.wait_for_timeout(650)
  part(p,'Base')
  r[label+'Before']=active(p)
  pt=r[label+'Point']=dial(p)
  p.mouse.click(*pt[:2])
  p.wait_for_timeout(260)
  r[label+'Selection']=active(p)
  if 'base' not in r[label+'Before'].lower() or not active(p):r[label+'Review']=True
  else:r[label]='dial' in active(p).lower()
def image(p):return Image.open(io.BytesIO(canvas(p).screenshot())).convert('RGB')
def delta(a,b):
 if a.size!=b.size:return 100
 diff=ImageChops.difference(a,b)
 rr,g,blue=diff.split()
 hist=ImageChops.lighter(ImageChops.lighter(rr,g),blue).histogram()
 return round(100*sum(hist[17:])/sum(hist),4)
def fit(tab,r,w):
 p=tab()
 s=p.locator('input[type=range]').first
 r['amount']=spread(p)
 part(p,'Dial')
 button(p,'#reset','reset').click()
 p.wait_for_timeout(700)
 r['firstReset']=s.input_value()
 if r['firstReset']!=r['amount']:spread(p)
 part(p,'Dial')
 orig=image(p)
 r['before']=dial(p)
 button(p,'#fit','fit').click()
 p.wait_for_timeout(880)
 r['after']=dial(p)
 r['larger']=r['after'][2]>r['before'][2]*1.2
 b=canvas(p).bounding_box()
 r['nearCenter']=all(abs(r['after'][i]-(b[k]+b[dim]/2))<b[dim]*.22 for i,k,dim in [(0,'x','width'),(1,'y','height')])
 button(p,'#reset','reset').click()
 p.wait_for_timeout(820)
 r['reset']=s.input_value()
 r['preserved']=r['reset']==r['amount']==r['firstReset']
 r['pixelChange']=delta(orig,image(p))
def interrupt(tab,r,w):
 p=tab()
 rect=canvas(p).bounding_box()
 x,y=[round(rect[k]+rect[dim]*.23) for k,dim in [('x','width'),('y','height')]]
 p.mouse.move(x,y)
 start=image(p)
 p.mouse.down()
 p.mouse.move(x+58,y+25,steps=6)
 p.wait_for_timeout(420)
 r['motion']=delta(start,image(p))
 p.evaluate("window.dispatchEvent(new Event('blur'))")
 p.wait_for_timeout(430)
 before=image(p)
 p.mouse.move(x+112,y+65,steps=5)
 p.wait_for_timeout(350)
 r['afterBlur']=delta(before,image(p))
 p.mouse.up()
 if r['motion']>.1:r['stopped']=r['afterBlur']<.15
def full(tab,r,w):
 p=tab()
 test=lambda:bool(p.evaluate("document.fullscreenElement!==null"))
 c=canvas(p)
 button(p,'#reset','reset').focus()
 p.keyboard.press('f')
 p.wait_for_timeout(470)
 r['outside']=test()
 if test():p.evaluate('document.exitFullscreen()');p.wait_for_timeout(390)
 c.focus()
 p.keyboard.press('f')
 p.wait_for_timeout(550)
 r['entered']=test()
 if test():
  p.keyboard.press('f')
  p.wait_for_timeout(540)
  r['toggleOff']=not test()
 if test():p.evaluate('document.exitFullscreen()');p.wait_for_timeout(380)
 button(p,'#full','full').click()
 p.wait_for_timeout(550)
 r['button']=test()
 if test():p.evaluate('document.exitFullscreen()')
def run():
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for f in sorted(out.glob('orbit-*.html')):
   if not f.with_suffix('.json').exists() or f.with_suffix('.results').exists():continue
   data=suite(b,f,[pick,fit,interrupt,full])
   f.with_suffix('.results').write_text(json.dumps(data,indent=2))
  b.close()
if __name__=='__main__':run()
