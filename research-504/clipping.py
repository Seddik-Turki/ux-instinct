from check import *
sample='Can we check this production reference before opening? SB-'+('1835X20'*13)
def inspect_log(e):
 return e.evaluate("""(root,sample)=>{
 let walker=document.createTreeWalker(root,NodeFilter.SHOW_TEXT),t
 while(t=walker.nextNode()){
  if(!t.data.includes(sample))continue
  let r=document.createRange();r.selectNodeContents(t)
  let left=0,right=innerWidth,bounds=[]
  for(let el=t.parentElement;el;el=el.parentElement){
   let box=el.getBoundingClientRect(),css=getComputedStyle(el);
   if(css.overflowX!=='visible'){
    left=Math.max(left,box.left+el.clientLeft);right=Math.min(right,box.left+el.clientLeft+el.clientWidth);
    bounds.push([el.id||el.tagName,css.overflowX,el.scrollWidth-el.clientWidth])
   }
  }
  let rects=[...r.getClientRects()]
  return {bounds,left,right,lines:rects.length,excess:Math.max(0,...rects.map(x=>Math.max(left-x.left,x.right-right))),rootExtra:root.scrollWidth-root.clientWidth}
 }
}""",sample)
rows=[]
with browser() as b:
 for n in sys.argv[1:] or cfg:
  for w in [390,680]:
   f=out/(n+'.html');path=root/'narrow'/f'{n}.{w}.json'
   if not path.exists():continue
   row=read(path)
   if not any(row[s]['logOver'] or row[s]['over'] for s in ['draft','result']):continue
   with application(b,f,w) as (tab,errors):
    p=tab();p.wait_for_timeout(1300);p.set_default_timeout(6600)
    insert(p,n,'chat',sample);locate(p,n,'send').click();p.wait_for_timeout(1100)
    item=inspect_log(locate(p,n,'log'));assert item and not errors
    print(n,w,item,flush=True)
    rows.append(dict(app=n,width=w,source=matches(f)['output'],**item))
Path('clipping.json').write_text(json.dumps(rows,indent=2))

