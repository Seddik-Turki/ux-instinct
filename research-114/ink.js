()=>{
 const warnings=[];
 for(const el of document.querySelectorAll('h1,h2,h3,[class*=brand],[class*=logo],button,summary')){
  if(!el.offsetWidth||!el.offsetHeight)continue;
  const style=getComputedStyle(el),size=parseFloat(style.fontSize);
  if(!(size>=14&&parseFloat(style.letterSpacing)<0))continue;
  for(const node of el.childNodes){
   if(node.nodeType!==3||!node.nodeValue.trim())continue;
   let text=node.nodeValue;
   if(!/^[\x20-\x7E]+$/.test(text))continue;
   if(style.textTransform==='uppercase')text=text.toUpperCase();
   const box=document.createElement('canvas');
   const scale=2,unit=Math.ceil(size*scale);
   box.width=unit*4;box.height=unit*2;
   const ctx=box.getContext('2d',{willReadFrequently:true});
   ctx.font=style.fontStyle+' '+style.fontWeight+' '+(size*scale)+'px '+style.fontFamily;
   const r=new Range(),hits=[];
   function pixels(c,offset){
    ctx.clearRect(0,0,box.width,box.height);
    ctx.fillText(c,unit+offset,unit*1.25);
    return ctx.getImageData(0,0,box.width,box.height).data
   }
   for(let i=1;i<text.length;i++){
    if(!/[a-z0-9]{2}/i.test(text.slice(i-1,i+1)))continue;
    r.setStart(node,i-1);r.setEnd(node,i);const first=r.getBoundingClientRect();
    r.setStart(node,i);r.setEnd(node,i+1);const second=r.getBoundingClientRect();
    if(Math.abs(first.top-second.top)>1||second.left<=first.left)continue;
    const dx=scale*(second.left-first.left);
    const a=pixels(text[i-1],0),b=pixels(text[i],dx);
    let area=0;
    for(let j=3;j<a.length;j+=4)if(a[j]>100&&b[j]>100)area++;
    if(area>=4)hits.push([i-1,text.slice(i-1,i+1),area/4])
   }
   if(hits.length)warnings.push({text:text.trim().slice(0,60),size,spacing:style.letterSpacing,hits});
  }
 }
 return warnings
}
