()=>{
 const boxes=[],narrow=[],warnings=[],cut=[],canvas=document.querySelector('canvas'),view=canvas.getBoundingClientRect(),seen=new Set();
 const add=(kind,str,l,r,top,b,owner)=>{
  if(!(r>l&&b>top))return;
  const id=JSON.stringify([kind,str,...[l,r,top,b].map(Math.round)]);
  if(seen.has(id))return;seen.add(id);
  const entry={kind,str,l,r,top,b,owner};
  if(l< -1||r>innerWidth+1||kind==='canvas'&&(l<view.left-1||r>view.right+1||top<view.top-1||b>view.bottom+1))cut.push([kind,str]);
  for(const a of boxes){
   const dx=Math.min(r,a.r)-Math.max(l,a.l),dy=Math.min(b,a.b)-Math.max(top,a.top);
   if(dx<=2||dy<=2||a.owner===owner&&kind==='dom')continue;
   if(kind===a.kind&&str===a.str&&Math.abs(l-a.l)<3&&Math.abs(top-a.top)<3)continue;
   if(dx*dy>.12*Math.min((r-l)*(b-top),(a.r-a.l)*(a.b-a.top)))warnings.push([a.kind,a.str,kind,str,Math.round(dx),Math.round(dy)]);
  }
  boxes.push(entry)
 };
 let n,walker=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);
 while(n=walker.nextNode()){
  const el=n.parentElement;
  if(!n.data.trim()||!el||el.closest('script,style,canvas,option,[hidden]'))continue;
  const css=getComputedStyle(el);
  if(css.visibility!=='visible'||css.opacity==='0'||!el.getClientRects().length)continue;
  const range=new Range();range.selectNodeContents(n);
  const label=n.data.trim().slice(0,55);
  if(parseFloat(css.letterSpacing)/parseFloat(css.fontSize)<-.05)narrow.push([label,css.letterSpacing,css.fontSize]);
  for(const rect of range.getClientRects())add('dom',label,rect.left,rect.right,rect.top,rect.bottom,el)
 }
 const sx=view.width/canvas.width,sy=view.height/canvas.height;
 for(const {str,l,r,top,b} of labels113(canvas))add('canvas',str,view.left+l*sx,view.left+r*sx,view.top+top*sy,view.top+b*sy,null);
 return {narrow,warnings:warnings.slice(0,18),cut:cut.slice(0,12),overflow:document.documentElement.scrollWidth>innerWidth+1,boxes:boxes.map(({owner,...rest})=>rest)}
}
