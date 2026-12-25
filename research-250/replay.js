const cues={};
for(const mode of ['narrow','fixed']){
 const overlap=mode==='narrow';
 cues[mode]=['Click the blue piece on the canvas.','Press Right.',overlap?'Hold Right and press Up.':'Release Right and press Up.',overlap?'Release Right, keep Up down and press Right again.':'Release Up and press Right again.','Release all keys.','Undo once.','Undo back to the start, up to three times total.','Redo the same number of times.'];
}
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
