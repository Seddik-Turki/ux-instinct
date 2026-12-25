()=>{
 const visible=r=>r.width>3&&r.height>4&&r.bottom>0&&r.right>0&&r.top<innerHeight&&r.left<innerWidth
 const cut=[],targets=[],clips=[]
 const nodes=[...document.querySelectorAll('button,[role=button],input:not([type=hidden]),textarea,[contenteditable=true],a[href]')]
 for(let [i,e] of nodes.entries()){
  const r=e.getBoundingClientRect(),x=r.left+r.width/2,y=r.top+r.height/2
  if(!visible(r)||getComputedStyle(e).visibility!=='visible')continue
  if(x>=0&&x<innerWidth&&y>=0&&y<innerHeight&&e.contains(document.elementFromPoint(x,y)))targets.push(i)
  if(e.scrollWidth-e.clientWidth>2&&e.clientWidth&&e.matches('button,a,[role=button]'))clips.push([i,Math.ceil(e.scrollWidth-e.clientWidth)])
 }
 let walker=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT),n,index=0
 while(n=walker.nextNode()){
  index++
  const el=n.parentElement
  if(!n.nodeValue.trim()||el.closest('style,script,svg,canvas,select,textarea,template'))continue
  const range=document.createRange();range.selectNodeContents(n)
  for(const t of range.getClientRects()){
   if(!visible(t))continue
   for(let a=el;a&&a!==document.body;a=a.parentElement){
    const c=getComputedStyle(a),b=a.getBoundingClientRect()
    if(!visible(b)||c.visibility!=='visible')break
    if((c.overflowX==='hidden'||c.overflowX==='clip')&&c.textOverflow!=='ellipsis'&&(t.right>b.right+3||t.left<b.left-3)&&t.right>b.left&&t.left<b.right){
     cut.push([index,a.tagName,Math.round(t.left),Math.round(t.top),Math.ceil(Math.max(t.right-b.right,b.left-t.left))]);break
    }
   }
  }
 }
 return {targets,clips,cut}
}
