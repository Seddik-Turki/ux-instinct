from chatcheck import *
stage=here/'stage';stage.mkdir(exist_ok=True)
def sliders(p):return p.locator('input[type=range]:visible,[role=slider]:visible')
def angles(p):return sliders(p).evaluate_all("es=>es.map(e=>Number(e.value??e.getAttribute('aria-valuenow')))")
def move(p,x,y,dx,cancel):
 p.mouse.move(x,y);p.mouse.down();p.mouse.move(x+dx,y,steps=10);p.wait_for_timeout(180)
 mid=angles(p)
 if cancel:p.keyboard.press('Escape')
 p.mouse.up();p.wait_for_timeout(300)
 return mid,angles(p)
def check(b,f,w,h):
 path=stage/(f.stem+'-'+str(w)+'.json')
 if path.exists():return
 r=dict(source=sha(f.read_bytes()),size=[w,h],controls=[])
 try:
  with application(b,f,w) as (tab,errors):
   r['errors']=errors
   p=tab();p.set_default_timeout(2800);p.set_viewport_size(dict(width=w,height=h));p.wait_for_timeout(1100)
   r['labels']=sliders(p).evaluate_all("es=>es.map(e=>[e.id,e.getAttribute('aria-label'),e.min,e.max,e.step])")
   r['initial']=angles(p)
   for step in range(1,51):
    p.keyboard.press('Tab')
    i=sliders(p).evaluate_all("es=>es.indexOf(document.activeElement)")
    if i<0:continue
    if i in [v['i'] for v in r['controls']]:break
    p.wait_for_timeout(410)
    t=sliders(p).nth(i)
    item=dict(i=i,tabs=step,before=angles(p))
    r['controls'].append(item)
    def key(k):
     p.keyboard.press(k);p.wait_for_timeout(190);return angles(p)
    item['plus']=key('ArrowRight')
    p.wait_for_timeout(260)
    item['view']=sha(p.screenshot(path=path.with_suffix('.'+str(i)+'.jpg'),quality=87))
    item['focus']=t.evaluate('e=>document.activeElement===e')
    item['hit']=t.evaluate("e=>{const r=e.getBoundingClientRect();return [.1,.5,.9].every(x=>e.contains(document.elementFromPoint(r.left+r.width*x,r.top+r.height*.5)))}")
    item['minus']=key('ArrowLeft')
    if w==680:
     for _ in range(4):p.keyboard.down('ArrowRight');p.wait_for_timeout(70)
     p.keyboard.up('ArrowRight');p.wait_for_timeout(230)
     item['hold']=angles(p);item['undo']=key('Control+z');item['redo']=key('Control+Shift+z')
     item['reset']=key('Control+z')
    if len(r['controls'])==len(r['initial']):break
   if w==680:
    p.set_viewport_size(dict(width=390,height=844));p.wait_for_timeout(780);r['return']=angles(p)
    r['restoredImage']=sha(p.screenshot(path=path.with_suffix('.restored.jpg'),quality=82))
   if w==1280 and sliders(p).count():
    t=sliders(p).first;t.scroll_into_view_if_needed();p.wait_for_timeout(250)
    box=t.bounding_box();x=box['x']+.41*box['width'];y=box['y']+.5*box['height']
    r['dragBefore']=angles(p);r['scrollBefore']=p.evaluate('scrollY')
    r['drag']=move(p,x,y,box['width']*.22,False)
    r['scrollAfter']=p.evaluate('scrollY')
    text=p.locator('textarea:visible,[contenteditable=true]:visible').first
    if text.count():
     text.click();p.keyboard.press('Control+Home')
     val=lambda:text.evaluate("e=>'value' in e?e.value:e.innerText")
     old=val();pose=angles(p);p.keyboard.insert_text('Scene cue 82 ');p.wait_for_timeout(300);r['edited']=val()!=old
     key('Control+z');r['localUndo']=val()==old and angles(p)==pose
 except Exception as e:r['issue']=type(e).__name__+' '+str(e)[:180]
 path.write_text(json.dumps(r));print(path.name,len(r['controls']),r.get('issue','ok'),flush=True)
def batch():
 with browser() as b:
  for n,_,_,_,f,r in jobs():
   if n==515 and r['valid']:
    for w,h in [(680,360),(1280,860),(390,844)]:check(b,f,w,h)
if __name__=='__main__':
 last=0;start=time.monotonic()
 while time.monotonic()-start<3*3600:
  files=list((folder(515)/'outputs').glob('*.json'))
  if len(files)>last and all(time.time()-f.stat().st_mtime>1 for f in files):
   batch();last=len(files)
   if last==12:break
  if '--once' in sys.argv:break
  time.sleep(24)
