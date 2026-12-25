"""Screen-space inspection with real pointer input on the original generated geometry."""
from form_probe import *
import math
def centroid(c):
 return c.evaluate("""e=>{
 const w=e.width,h=e.height,d=e.getContext('2d').getImageData(0,0,w,h).data;
 let x=0,y=0,n=0;
 for(let i=0;i<d.length;i+=4){
 let [r,g,b]=[d[i],d[i+1],d[i+2]];
 if(d[i+3]>180&&r>95&&r>g*1.2&&g>r*.54&&g>b*1.6){
 x+=(i/4)%w;y+=Math.floor(i/4/w);n++}}
 return n?[x/n/w,y/n/h,n/w/h].map(k=>+k.toFixed(4)):null}""")
def probe(ctx,f,w):
 p,fr,errors=mount(ctx,f,w)
 p.wait_for_timeout(500)
 p.screenshot(path=out/(f.stem+str(w)+'.png'))
 c=fr.locator('canvas')
 def pos():
  c.scroll_into_view_if_needed()
  r=c.bounding_box()
  return r['x'],r['y'],r['width'],r['height']
 def label():return fr.locator('#name,h2').first.text_content().strip()
 def tap():
  x,y,width,height=pos()
  m=centroid(c)
  assert m,'amber mask empty'
  p.touchscreen.tap(x+width*m[0],y+height*m[1])
  p.wait_for_timeout(200)
 def drag(cancel=False):
  x,y,width,height=pos()
  p.mouse.move(x+.38*width,y+.44*height)
  p.mouse.down()
  p.mouse.move(x+.66*width,y+.69*height,steps=9)
  if cancel:
   c.evaluate("e=>e.dispatchEvent(new PointerEvent('pointercancel',{pointerId:1,pointerType:'mouse',bubbles:true}))")
   p.wait_for_timeout(750)
   before=c.evaluate("e=>e.toDataURL()")
   p.mouse.move(x+.42*width,y+.30*height,steps=5)
   p.wait_for_timeout(500)
   result=before==c.evaluate("e=>e.toDataURL()")
   p.mouse.up()
   return result
  p.mouse.up()
  p.wait_for_timeout(900)
 x,y,width,height=pos()
 r=dict(errors=errors,overflow=fr.evaluate('document.documentElement.scrollWidth>innerWidth'),size=[width,height],rest=centroid(c))
 tap()
 r['picked']=label()=='Keycap'
 if not r['picked']:fr.locator('button.row').first.click()
 fr.locator('#frame').click()
 p.wait_for_timeout(1350)
 r['framed']=centroid(c)
 drag()
 r['orbited']=centroid(c)
 r['drag_keeps_selection']=label()=='Keycap'
 if r['framed'] and r['orbited']:r['shift']=round(math.dist(r['framed'][:2],r['orbited'][:2]),4)
 fr.locator('button.row').nth(1).click()
 r['list_sync']=label()=='Stem'
 fr.locator('#overview').click()
 p.wait_for_timeout(1400)
 r['overview_selection']=label()
 r['overview']=centroid(c)
 p.set_viewport_size({'width':w-27,'height':800})
 p.wait_for_timeout(450)
 tap()
 r['pick_after_resize']=label()=='Keycap'
 r['isolated_synthetic_cancel']=drag(True)
 p.close()
 return r
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge',args=['--disable-lcd-text','--disable-gpu'])
 results={}
 for f in sorted(out.glob('parts-*.html')):
  if len(sys.argv)>1 and not any(x in f.stem for x in sys.argv[1:]):continue
  for w in (390,1280):
   ctx=b.new_context(viewport=dict(width=w,height=860),has_touch=True,offline=True)
   try:r=probe(ctx,f,w)
   except Exception as e:r={'inconclusive':str(e)[:225]}
   print(f.stem,w,r,flush=True)
   results[f.stem+str(w)]=r
   ctx.close()
 b.close()
 (root/('parts-results.json' if len(sys.argv)==1 else 'parts-test.json')).write_text(json.dumps(results,indent=2))
