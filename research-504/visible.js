() => {
 const bounds = (rect,anc) => {
  let x=Math.max(0,rect.left),y=Math.max(0,rect.top),r=Math.min(innerWidth,rect.right),b=Math.min(innerHeight,rect.bottom);
  for(let el=anc;el;el=el.parentElement){
   if(el.matches('details:not([open])')){
    const summary=el.querySelector(':scope > summary');
    if(!summary||!summary.contains(anc))return;
   }
   const style=getComputedStyle(el);
   if(style.display==='none'||style.visibility!=='visible'||Number(style.opacity)<.15)return;
   if(style.overflowX==='visible'&&style.overflowY==='visible')continue;
   const box=el.getBoundingClientRect();
   if(style.overflowX!=='visible'){x=Math.max(x,box.left);r=Math.min(r,box.right)}
   if(style.overflowY!=='visible'){y=Math.max(y,box.top);b=Math.min(b,box.bottom)}
  }
  if(r-x>4&&b-y>5)return {x,y,r,b};
 };
 const sources=new WeakMap(),runs=[],hits=[],selfHits=[],walker=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);
 let node;
 while(node=walker.nextNode()){
  const parent=node.parentElement,content=node.textContent.trim();
  if(!parent||!content||parent.closest('script,style,svg,canvas,select,noscript,textarea,template'))continue;
  const range=document.createRange();range.selectNodeContents(node);
  for(const rect of range.getClientRects()){
   const span=bounds(rect,parent);
   if(!span)continue;
   const box={...span,label:content.slice(0,50),owner:parent.id||parent.tagName};
   sources.set(box,node);for(const other of runs){
    const dx=Math.min(box.r,other.r)-Math.max(box.x,other.x);
    const dy=Math.min(box.b,other.b)-Math.max(box.y,other.y);
    if(dx>5&&dy>Math.max(4,0.32*Math.min(box.b-box.y,other.b-other.y)))(sources.get(other)===node && other.y===box.y && other.b===box.b ? selfHits : hits).push([other,box]);
   }
   runs.push(box)
  }
 }
 return {selfHits:selfHits.length,rawTotal:hits.length+selfHits.length,lines:runs.length,overlap:hits.slice(0,24),total:hits.length,overflow:document.documentElement.scrollWidth-innerWidth}
}
