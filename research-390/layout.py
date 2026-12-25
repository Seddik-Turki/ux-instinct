from common import *
from concurrent.futures import ThreadPoolExecutor
folder=root/'layout'
folder.mkdir(exist_ok=True)
audit="""()=>{
 const boxes=[],hits=[],clips=[];
 const walk=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT)
 while(walk.nextNode()){
 const n=walk.currentNode,e=n.parentElement;
 if(!n.textContent.trim()||e.closest('script,style,template,textarea,option,svg,[hidden]')||!e.checkVisibility({opacityProperty:true,visibilityProperty:true}))continue;
 const range=new Range();range.selectNodeContents(n);
 for(const b of range.getClientRects()){
 if(b.width<3||b.height<5||b.bottom<=0||b.top>=innerHeight)continue;
 const x=Math.max(0,Math.min(innerWidth-1,b.left+b.width/2)),y=Math.max(0,Math.min(innerHeight-1,b.top+b.height/2));
 if(!document.elementsFromPoint(x,y).some(z=>z===e||e.contains(z)||z===e.parentElement))continue;
 const s=n.textContent.trim().slice(0,42);
 if(b.right>innerWidth+3||b.left< -3)clips.push(s)
 for(const a of boxes){
 if(a.n===n)continue;
 const w=Math.min(a.b.right,b.right)-Math.max(a.b.left,b.left);
 const h=Math.min(a.b.bottom,b.bottom)-Math.max(a.b.top,b.top);
 if(w>=5&&h>=Math.min(a.b.height,b.height)*.45&&w*h>55)hits.push([a.s,s,Math.round(w),Math.round(h)])
 }
 boxes.push({n,b,s})
 }}
 return {hits,clips,count:boxes.length,overflow:document.documentElement.scrollWidth-innerWidth}
}"""
def test(f):
 dest=folder/(f.stem+'.json')
 if dest.exists():return
 data=dict(source=matches(f)['output'],views={})
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  with application(b,f,1280) as (tab,errors):
   p=tab()
   for w in [1280,680,390]:
    p.set_viewport_size({'width':w,'height':860})
    p.wait_for_timeout(940)
    row=p.evaluate(audit)
    row['image']=sha(p.screenshot(path=folder/(f.stem+'.'+str(w)+'.jpg'),quality=82))
    data['views'][w]=row
   data['errors']=errors
   dest.write_text(json.dumps(data))
   print(f.stem,[(w,len(v['hits']),len(v['clips']),v['overflow']) for w,v in data['views'].items()],errors,flush=True)
  b.close()
with ThreadPoolExecutor(2) as pool:list(pool.map(test,sorted(out.glob('*.html'))))

