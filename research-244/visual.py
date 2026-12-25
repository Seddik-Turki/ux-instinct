from transfer import *
check=get(root/'layout.py').split('check=r"""')[1].split('"""')[0]
probe="""()=>{
 const labels=[...document.querySelectorAll('svg text,svg tspan')].filter(e=>!e.querySelector('tspan')&&e.textContent.trim()&&e.checkVisibility({opacityProperty:true,visibilityProperty:true})).map(e=>({t:e.textContent.trim().slice(0,30),p:e.getBoundingClientRect()})).filter(({p})=>p.width>0&&p.height>0&&p.bottom>0&&p.right>0&&p.left<innerWidth&&p.top<innerHeight)
 const flags=[];
 for(let i=0;i<labels.length;i++){
  const {t,p}=labels[i];
  for(const b of labels.slice(0,i)){
   const q=b.p;
   if(Math.min(p.right,q.right)-Math.max(p.left,q.left)>2&&Math.min(p.bottom,q.bottom)-Math.max(p.top,q.top)>Math.min(p.height,q.height)*.3)flags.push([b.t,t]);
  }
 }
 const clips=[...document.querySelectorAll('button,[role=tab],label,h1,h2,h3,summary')].filter(e=>e.checkVisibility()&&e.clientWidth&&e.innerText.trim()&&e.scrollWidth>e.clientWidth+3&&getComputedStyle(e).overflowX!=='auto').map(e=>[e.innerText.trim().slice(0,25),e.scrollWidth-e.clientWidth])
 return {flags,count:labels.length,clips}
}"""
def inspect(p):
 rows=[]
 for f in p.frames:
  if f!=p.main_frame and not f.frame_element().is_visible():continue
  rows.append(dict(layout=f.evaluate(check),svg=f.evaluate(probe)))
 return rows
def run(p,f,w,r):
 p.wait_for_timeout(740)
 name=f.stem
 for key in ['home','other']:
  if key=='other':
   for sel in cfg[name].get('beforeNav',[]):
    if p.locator(sel).first.is_visible():p.locator(sel).first.click()
   interact(p,key,name)
   for sel in cfg[name].get('afterNav',[]):
    if p.locator(sel).first.is_visible():p.locator(sel).first.click()
   t=fields(p,name)[1]
   t.click()
   p.keyboard.insert_text('Can we soften the shadow on the left?')
   p.wait_for_timeout(400)
  r[key]=inspect(p)
  p.screenshot(path=f.with_suffix('.'+key+str(w)+'.jpg'),type='jpeg',quality=84)
  if key=='other':
   send=getloc(p,'send',name)
   r['send']=send.evaluate("""e=>{const b=e.getBoundingClientRect(),d=e.ownerDocument,t=d.elementFromPoint(b.x+b.width/2,b.y+b.height/2);return [e.contains(t),t?.tagName,b.width,b.height]}""")
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for name in sorted(cfg):
  if len(sys.argv)>1 and sys.argv[1] not in name:continue
  f=out/(name+'.html')
  for w in [390,640,1280]:
   dest=f.with_suffix('.visual'+str(w))
   if dest.exists():continue
   with application(b,f,w) as (tab,errors):
    r=dict(source=matches(f)['output'],errors=errors)
    try:
     p=tab()
     p.set_default_timeout(4500)
     run(p,f,w,r)
    except Exception as ex:r['issue']=repr(ex)[:160]
    dest.write_text(json.dumps(r))
    print(name,w,r.get('issue'),r.get('send'),flush=True)
 b.close()
