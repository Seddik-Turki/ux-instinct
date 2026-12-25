()=>{
 const walker=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT),out=[]
 let n,i=0
 while(n=walker.nextNode()){
  i++
  const e=n.parentElement
  if(!n.data.trim()||e.closest('style,script,textarea,svg,canvas,select,template,[disabled],[aria-disabled=true]'))continue
  const s=getComputedStyle(e),m=s.webkitTextFillColor.match(/^rgb\((\d+), (\d+), (\d+)\)$/)
  if(!m||s.visibility!='visible'||s.textShadow!='none')continue
  let good=true
  for(let a=e;a;a=a.parentElement){
   const c=getComputedStyle(a)
   if(c.opacity!='1'||c.filter!='none'||c.mixBlendMode!='normal'||c.backgroundClip=='text'){good=false;break}
  }
  if(!good)continue
  let r=document.createRange();r.selectNodeContents(n)
  for(let b of r.getClientRects()){
   if(b.left<0||b.right>innerWidth||b.top<0||b.bottom>innerHeight||b.width<12||b.height<7)continue
   const hit=document.elementFromPoint(b.x+b.width/2,b.y+b.height/2)
   if(!hit||!e.contains(hit))continue
   const size=parseFloat(s.fontSize),large=size>=24||size>=18.67&&+s.fontWeight>=700
   out.push({i,rect:[Math.floor(b.left),Math.floor(b.top),Math.ceil(b.right),Math.ceil(b.bottom)],color:m.slice(1).map(Number),size,large,action:!!e.closest('button,a[href],label,[role=button],[role=tab]')})
  }
 }
 return out
}
