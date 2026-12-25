from workflow import *
def test(tab,name,h):
 p=tab()
 p.set_viewport_size(dict(width=1280,height=h))
 p.wait_for_timeout(680)
 interact(p,'home',name)
 interact(p,'toggle',name)
 write(p,fields(p,name)[1],draft)
 total=getloc(p,'ingredients',name)
 total.scroll_into_view_if_needed()
 p.wait_for_timeout(260)
 r={}
 r['price']=total.evaluate("""e=>{
 const walker=document.createTreeWalker(e,NodeFilter.SHOW_TEXT),out=[];
 for(let t;t=walker.nextNode();){
 if(!t.textContent.trim())continue;
 const range=document.createRange();range.selectNodeContents(t)
 for(let b of range.getClientRects()){
 if(b.width<2||b.height<3)continue
 const hits=[.2,.5,.8].map(k=>e.contains(document.elementFromPoint(b.x+k*b.width,b.y+b.height/2)));
 out.push([t.textContent.trim().slice(0,32),hits])
 }}
 return out
 }""")
 r['clear']=bool(r['price']) and all(all(hits) for _,hits in r['price'])
 if not r['clear']:p.screenshot(path=out/(name+'.price'+str(h)+'.png'))
 button=getloc(p,'send',name)
 button.scroll_into_view_if_needed()
 p.wait_for_timeout(420)
 box=button.bounding_box()
 x=box['x']+box['width']/2
 y=box['y']+box['height']/2
 r['center']=[round(x,1),round(y,1)]
 r['target']=p.evaluate('([x,y])=>{let e=document.elementFromPoint(x,y);return [e?.tagName,e?.id,e?.className?.toString()]}',[x,y])
 button.evaluate("e=>{window.received=false;e.addEventListener('click',v=>window.received=v.isTrusted,{once:true})}")
 p.mouse.click(x,y)
 p.wait_for_timeout(560)
 r['clicked']=button.evaluate('e=>window.received===true')
 if not r['clicked']:p.screenshot(path=out/(name+'.center'+str(h)+'.png'))
 return r
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for name in cfg:
  if cfg[name].get('startupError') or len(sys.argv)>1 and sys.argv[1] not in name:continue
  f=out/(name+'.html')
  matches(f)
  dest=f.with_suffix('.heights')
  if dest.exists():continue
  rows={}
  for h in (860,720,600):
   with application(b,f,1280) as (tab,errors):
    try:rows[h]=test(tab,name,h)
    except Exception as e:rows[h]=dict(issue=repr(e)[:175])
    if errors:rows[h]['errors']=errors
  dest.write_text(json.dumps(rows))
  print(name,[(h,r.get('clear'),r.get('clicked'),r.get('issue')) for h,r in rows.items()],flush=True)
 b.close()
