from workflow import *
from geometry import *
def top(p,n):
 c=cfg.get(n,{})
 if c.get('scrollEnd'):
  p.evaluate("window.scrollTo(0,document.documentElement.scrollHeight)");p.wait_for_timeout(550);return
 if c.get('dual'):return
 if c.get('top'):
  t=loc(p,n,'top')
  if c.get('option'):t.select_option(label=c['option'])
  else:t.click()
 else:
  rx=re.compile(r'\b(front|elevation)\b',re.I)
  t=p.get_by_role('button',name=rx)
  if t.count():t.first.click()
  elif p.locator('select option').filter(has_text=rx).count():
   o=p.locator('select option').filter(has_text=rx).first
   o.locator('..').select_option(label=o.text_content())
  else:p.get_by_text(rx).first.click()
 p.wait_for_timeout(890)
def view(p,n,tag,path):
 p.wait_for_timeout(170)
 b=p.locator(cfg.get(n,{}).get('surface','canvas:visible')).first.bounding_box()
 bounds=[round(b['x']),round(b['y']),round(b['x']+b['width']),round(b['y']+b['height'])]
 im=Image.open(io.BytesIO(p.screenshot()))
 if path:im.convert('RGB').save(path,quality=83)
 c=cfg.get(n,{})
 pivot=c.get('pivot' if p.viewport_size['width']==1280 else 'smallPivot')
 m=measure(im,bounds,pivot)
 text=p.locator('body').inner_text()
 fields=p.locator('input:visible').evaluate_all("es=>es.map(e=>[e.id,e.type,e.value,e.getAttribute('aria-label')])")
 panel=[]
 if c.get('panel'):
  panel=p.locator(c['panel']).evaluate_all("es=>es.map(e=>e.getAttribute('aria-valuenow')||e.value||e.textContent.trim())")
 return dict(panel=panel,bounds=bounds,blue=m,degrees=re.findall(r'[-−+]?\d+(?:[.,]\d+)?\s*°',text),inputs=fields,text=text[:2400])
def run(tab,f,r,mode):
 n=f.stem
 p=tab();p.wait_for_timeout(580)
 top(p,n)
 def snap(tag):
  v=view(p,n,tag,out/(n+'.'+mode+'.'+tag+'.jpg'))
  r[tag]=v
  return v
 a=snap('top')
 if mode=='scout':return
 c=cfg[n]
 pivot=c['pivot']
 grip=c.get('grip') or a['blue']['grip']
 r['pivot']=pivot;r['grip']=grip
 assert p.evaluate("([x,y])=>!!document.elementFromPoint(x,y)?.matches('#stage[role=application],#elevation-view,#installation-view') || !!document.elementFromPoint(x,y)?.closest('canvas,svg,[data-uxscene]')",grip),'covered'
 direction=c.get('direction',1)
 p.evaluate("""()=>{window.receipts=[];for(let k of ['pointerdown','pointermove','pointerup','lostpointercapture','pointercancel','keydown','resize'])window.addEventListener(k,e=>receipts.push([k,e.isTrusted,e.clientX,e.clientY,e.buttons,e.key]),true)}""")
 p.mouse.move(*grip);p.mouse.down()
 snap('grab')
 for j in range(1,17):
  q=stroke(pivot,grip,j*2*direction)
  p.mouse.move(*q)
  if j==8:snap('half')
 snap('turn')
 if mode=='cancel':
  p.keyboard.press('Escape');snap('escape')
  p.mouse.move(*stroke(pivot,grip,43*direction))
 elif mode=='resize':
  p.set_viewport_size(dict(width=1120,height=860));p.wait_for_timeout(520);snap('resize')
  p.mouse.move(q[0]+2,q[1]);snap('tiny')
 p.mouse.up();snap('drop')
 r['events']=p.evaluate('receipts')
 if mode!='cancel':
  p.keyboard.press('Control+z');snap('undo')
  p.keyboard.press('Control+Shift+z');snap('redo')
 p.reload(timeout=16000);p.wait_for_timeout(620)
 try:top(p,n)
 except Exception:pass
 snap('reload')
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for f in sorted(out.glob('show*.html')):
   if len(sys.argv)>2 and not any(k in f.stem for k in sys.argv[2:]):continue
   for mode in sys.argv[1].split(','):
    dest=f.with_suffix('.'+mode)
    if dest.exists():continue
    with application(b,f,1280) as (tab,errors):
     r=dict(source=matches(f)['output'],errors=errors)
     try:run(tab,f,r,mode)
     except Exception as e:r['issue']=str(e)[:190] or type(e).__name__
     dest.write_text(json.dumps(r))
     print(n if False else f.stem,mode,r.get('issue'),errors[:1],[(k,v['degrees'][:4],(v['blue'] or {}).get('axis')) for k,v in r.items() if isinstance(v,dict) and 'blue' in v and k in ['top','turn','drop']],flush=True)
  b.close()
