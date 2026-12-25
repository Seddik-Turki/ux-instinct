const cues={resize:['Select the blue item at desktop width.','Tap Right once.','Narrow to 390 × 800. Compare labels below.','Undo in portrait.','Resize to 740 × 390. Check the shorter window below.','Redo in landscape.','Widen to 1280 × 800.','Undo again.','Redo again.']};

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
  const key=({2:'narrow',3:'undo',4:'side'})[step];
  if(key){
   const img=new Image(),group=document.createElement('div');
   group.append(document.createTextNode('Side '+'AB'[i]),img);
   img.style.cssText='display:block;max-width:100%;height:auto';
   img.alt='Recorded viewport '+'AB'[i];img.src='data:image/jpeg;base64,'+rec.trace[Number(i===sides[index])].images[key];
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
