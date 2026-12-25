from common import *
# Text ranges, clipped to scroll containers. Ignore whitespace and near-touching glyph boxes.
check=r"""()=>{
 const boxes=[],hits=[],walker=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT)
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
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in sorted(out.glob('show*.html')):
  dest=f.with_suffix('.layout')
  if dest.exists() or not f.with_suffix('.json').exists():continue
  matches(f)
  rows={}
  for w in (320,390,600,768,900,1040,1280):
   with application(b,f,w) as (tab,errors):
    p=tab()
    p.wait_for_timeout(580)
    rows[w]=p.evaluate(check)
    if rows[w]['hits'] or rows[w]['overflow']:
     print(f.stem,w,rows[w],flush=True)
     p.screenshot(path=f.with_suffix('.collision'+str(w)+'.jpg'))
  dest.write_text(json.dumps(rows))
 b.close()

