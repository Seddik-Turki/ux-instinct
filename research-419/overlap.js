()=>{
const walker=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT),boxes=[],range=document.createRange()
while(walker.nextNode()){
 const t=walker.currentNode,e=t.parentElement
 if(!t.textContent.trim()||e.closest('style,script,textarea,svg,option,noscript')||!e.checkVisibility({opacityProperty:true,visibilityProperty:true}))continue
 if(parseFloat(getComputedStyle(e).fontSize)<8)continue
 range.selectNodeContents(t)
 for(let r of range.getClientRects()){
  let x=Math.max(0,r.left),y=Math.max(0,r.top),right=Math.min(innerWidth,r.right),bottom=Math.min(innerHeight,r.bottom)
  for(let p=e;p;p=p.parentElement){
   const b=p.getBoundingClientRect(),s=getComputedStyle(p)
   if(s.overflowX!=='visible'){x=Math.max(x,b.left);right=Math.min(right,b.right)}
   if(s.overflowY!=='visible'){y=Math.max(y,b.top);bottom=Math.min(bottom,b.bottom)}
  }
  if(right-x<6||bottom-y<7)continue
  boxes.push({e,t,x,y,right,bottom})
 }
}
const issues=[]
for(let i=0;i<boxes.length;i++)for(const b of boxes.slice(i+1)){
 const a=boxes[i]
 if(a.t===b.t)continue
 const w=Math.min(a.right,b.right)-Math.max(a.x,b.x),h=Math.min(a.bottom,b.bottom)-Math.max(a.y,b.y)
 if(w>5&&h>Math.max(5,0.35*Math.min(a.bottom-a.y,b.bottom-b.y)))issues.push([a.t.textContent.trim().slice(0,32),b.t.textContent.trim().slice(0,32),Math.round(w),Math.round(h)])
}
const clipped=[...document.querySelectorAll('button,[role=button],[role=tab],label')].filter(e=>e.clientWidth>8&&e.scrollWidth>e.clientWidth+3&&e.getBoundingClientRect().top<innerHeight&&e.getBoundingClientRect().bottom>0).map(e=>[e.innerText.slice(0,40),e.scrollWidth-e.clientWidth])
return {width:innerWidth,overflow:document.documentElement.scrollWidth-innerWidth,boxes:boxes.length,issues,clipped}
}
