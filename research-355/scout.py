from common import *
check=r"""()=>{
 const boxes=[],hits=[],walker=document.createTreeWalker(document.querySelector('dialog:modal')||document.body,NodeFilter.SHOW_TEXT)
 for(let t;t=walker.nextNode();){
 let e=t.parentElement
 if(e.closest('script,style,canvas,textarea,select,svg')||!t.textContent.trim()||!e.checkVisibility({opacityProperty:true,visibilityProperty:true}))continue
 let r=new Range()
 r.selectNodeContents(t)
 for(let b of r.getClientRects()){
 let l=Math.max(b.left,0),x=Math.min(b.right,innerWidth),y=Math.max(0,b.top),d=Math.min(b.bottom,innerHeight)
 for(let a=e;a;a=a.parentElement){
 let c=getComputedStyle(a),p=a.getBoundingClientRect()
 if(c.overflowX!='visible'){l=Math.max(l,p.left);x=Math.min(x,p.right)}
 if(c.overflowY!='visible'){y=Math.max(y,p.top);d=Math.min(d,p.bottom)}
 }
 if(x-l<4||d-y<6)continue
 for(let z of boxes)if(z.t!==t&&Math.min(x,z.x)-Math.max(l,z.l)>4&&Math.min(d,z.d)-Math.max(y,z.y)>Math.min(d-y,z.d-z.y)*.33)hits.push([z.t.textContent.trim().slice(0,30),t.textContent.trim().slice(0,30)])
 boxes.push({l,x,y,d,t})
 }
 }
 return {hits,visible:boxes.length,overflow:document.documentElement.scrollWidth>innerWidth+1}
}"""
def scout(b,f):
 for w in [1280,390,320,600,768]:
  dest=f.with_suffix('.'+str(w))
  if dest.exists():continue
  with application(b,f,w) as (tab,errors):
   p=tab()
   p.wait_for_timeout(790)
   d=dict(source=matches(f)['output'],text=p.locator('body').inner_text(),errors=errors)
   d['layout']=p.evaluate(check)
   d['controls']=p.locator('button:visible,input:visible,textarea:visible,iframe:visible,[contenteditable]:visible,[tabindex]:visible,[role=tab]:visible,[role=button]:visible,select:visible').evaluate_all("es=>es.map(e=>[e.tagName,e.id,e.className,e.getAttribute('aria-label')||e.title,(e.innerText||e.value||'').slice(0,33)])")
   p.screenshot(path=f.with_suffix('.'+str(w)+'.jpg'),quality=88)
   dest.write_text(json.dumps(d))
   print(f.stem,w,len(d['controls']),errors,flush=True)
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in sorted(out.glob('show*.html')):
  if len(sys.argv)>1 and f.stem!=sys.argv[1]:continue
  if f.with_suffix('.json').exists():scout(b,f)
 b.close()
