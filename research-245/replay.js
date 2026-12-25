const cues={};
for(const mode of ['narrow','fixed'])cues[mode]=['Start at 1280 pixels wide.','Drag the blue object 45 pixels right and 21 down. Keep holding.',mode==='fixed'?'Wait without moving the mouse.':'Narrow the viewport to 1040 pixels. Do not move the pointer.','Move just two pixels to the right. Compare the blue coordinates.','Release the object.','Undo the drag.','Redo it.'];
let step=0;
function drawSteps(t=0){
 const mode=$('method').value, actions=cues[mode],rec=records[index];
 step=t;
 $('cue').textContent=actions[step];
 $('counter').textContent=(step+1)+' of '+actions.length;
 $('prevStep').disabled=!step;
 $('nextStep').textContent=step===actions.length-1?'Start over':'Next step';
 $('steps').replaceChildren();$('pictures').replaceChildren();
 for(let i=0;i<2;i++){
  const key=({1:'preview',2:'resized',3:'tiny'})[step];
  if(key){
   const img=new Image(),group=document.createElement('div');
   group.append(document.createTextNode('Side '+'AB'[i]));const zoom=document.createElement('button');zoom.style.cssText='width:100%;padding:0;border:0;background:transparent;cursor:zoom-in';zoom.append(img);
   zoom.onclick=()=>{const dialog=$('zoomShot');dialog.querySelector('img').src=img.src;dialog.showModal()};
   group.append(zoom);
   img.style.cssText='display:block;max-width:100%;height:auto';
   img.alt='Recorded viewport '+'AB'[i];img.src='data:image/jpeg;base64,'+rec.trace[Number(i===sides[index])].images[mode+key];
   $('pictures').append(group);
  }
  const tr=$('steps').insertRow(), trace=rec.trace[Number(i===sides[index])][mode];
  tr.insertCell().textContent=labels[i];
  trace[step].forEach((coords,k)=>{
   const cell=tr.insertCell();
   cell.textContent=coords.map(v=>v.toFixed(2)).join(', ');
   if(step&&coords.some((v,j)=>v!==trace[step-1][k][j]))cell.className='changed';
  })
 }
}
$('method').onchange=()=>drawSteps();
$('nextStep').onclick=()=>drawSteps((step+1)%cues[$('method').value].length);
$('prevStep').onclick=()=>drawSteps(Math.max(0,step-1));
$('replay').addEventListener('keydown',e=>{
 if(e.isComposing||e.ctrlKey||e.shiftKey||e.altKey||e.metaKey||!['nextStep','prevStep'].includes(e.target.id)||!['ArrowRight','ArrowLeft'].includes(e.key))return;
 e.preventDefault();
 drawSteps(Math.min(cues[$('method').value].length-1,Math.max(0,step+(e.key==='ArrowRight'?1:-1))));
 if(!step)$('nextStep').focus();
});
