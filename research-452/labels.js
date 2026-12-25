function placeLabels(){
 const box=scene.getBoundingClientRect();
 const rect=e=>{const b=e.getBoundingClientRect();return [b.left-box.left,b.top-box.top,b.right-box.left,b.bottom-box.top]};
 const occupied=[...scene.querySelectorAll('.scene-heading,.expand,.hint,.view-controls')].filter(e=>e.offsetWidth).map(rect);
 const places=[];
 for(const tag of tags){
  if(tag.style.visibility==='hidden')continue;
  const x=parseFloat(tag.style.left),y=parseFloat(tag.style.top)+20;
  const w=tag.offsetWidth,h=tag.offsetHeight;
  let best=null;
  const horizontal=[x,...occupied.flatMap(([l,t,r,b])=>[l-7-w/2,r+7+w/2])];
  const vertical=[y-20,y+h+20,...occupied.flatMap(([l,t,r,b])=>[t-7,b+h+7])];
  for(let cx of horizontal)for(let bottom of vertical){
   cx=clamp(cx,6+w/2,W-w/2-6);
   bottom=clamp(bottom,h+6,H-6);
   const candidate=[cx-w/2,bottom-h,cx+w/2,bottom];
   if(occupied.some(([l,t,r,b])=>candidate[0]<r+5&&candidate[2]>l-5&&bottom>t-5&&bottom-h<b+5))continue;
   const above=bottom<=y,dy=y-(above?bottom:bottom-h),dx=x-cx;
   if(!above&&bottom-h<y&&Math.abs(dx)<w/2+6)continue;
   const cost=dx*dx+(bottom-y+20)**2*1.6+(above?0:900);
   if(!best||cost<best.cost)best={candidate,cost,cx,bottom,dx,dy,above};
  }
  if(!best)continue;
  occupied.push(best.candidate);
  places.push([tag,best]);
 }
 for(const [tag,{cx,bottom,dx,dy,above}] of places){
  tag.style.left=cx+'px';tag.style.top=bottom+'px';
  tag.style.setProperty('--start',above?'100%':'0%');
  tag.style.setProperty('--lead',Math.hypot(dx,dy)+'px');
  tag.style.setProperty('--tilt',Math.atan2(-dx,dy)+'rad');
  tag.style.setProperty('--dx',dx+'px');tag.style.setProperty('--dy',dy+'px');
 }
}
