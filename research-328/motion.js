(()=>{
 let tick=0;
 const keys=['orbit','held','window','tiny','drop','undo'],buttons=Array.from($('keySteps').children);
 const clamp=(v,max)=>Math.max(0,Math.min(max,v));
 function draw(){
  buttons.forEach((b,i)=>b.setAttribute('aria-pressed',String(tick===i)));
  const mode=$('dragDir').value;
  const wall=$('motion').querySelector('.mo-cards');
  wall.replaceChildren();
  $('moHelp').textContent=['Rotate the camera before picking Iris.','Move the planter 65 px left and 15 px down. Keep holding.',mode==='resize'?'Narrow the window by 160 px with the pointer still held.':'Keep the pointer still and the window unchanged.','Move just two pixels to the right. Does the planter jump?','Release the pointer. Does Iris keep its position?','Undo once. Compare with the starting coordinates.'][tick];
  for(let j=0;j<2;j++){
   const run=records[index].runs[Number(j===sides[index])][mode],d=run[keys[tick]];
   const fig=document.createElement('figure'),img=document.createElement('img'),cap=document.createElement('figcaption');
   const [x,z]=d.coords[1], [u,v]=run.held.coords[1];
   const version='Version '+labels[j];
   cap.textContent=version+' · X '+x+' m · Z '+z+' m'+(tick>=2&&tick<=4?' · '+Math.hypot(x-u,z-v).toFixed(2)+' m from drag position':'');
   img.alt=version+' · '+buttons[tick].textContent;
   img.style.cssText='position:static;height:auto;width:100%;border-radius:9px';
   img.src='data:image/jpeg;base64,'+d.img;
   fig.append(cap,img);wall.append(fig);
  }
 }
 $('motionOpen').onclick=()=>{tick=0;draw();$('motion').showModal();buttons[0].focus()};
 $('exitMotion').onclick=()=>$('motion').close();
 $('dragDir').onchange=draw;
 buttons.forEach((b,i)=>{
  b.onclick=()=>{tick=i;draw()};
  b.onkeydown=e=>{
   if(e.shiftKey||e.altKey||e.metaKey||e.ctrlKey||e.isComposing||!['ArrowLeft','ArrowRight'].includes(e.key))return;
   e.preventDefault();
   tick=clamp(tick+(e.key==='ArrowRight'?1:-1),5);buttons[tick].focus();draw()
  }
 })
})();