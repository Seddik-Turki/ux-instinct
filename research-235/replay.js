const cues={
fromTitle:['Select the blue item.','Focus the name, press Home and hold Right.','Click the blue item while holding Right.','Repeat Right before releasing.','Release Right.','Tap Right once.','Undo the movement.','Redo it.','Reload the saved scene.'],
cross:['Select the blue item.','Hold Right.','Click the name. Press Home and let Right repeat.','Click the item again with Right still down.','Repeat Right without releasing.','Release Right.','Tap Right once.','Undo the tap.','Undo the first movement.','Redo the first movement.','Redo the tap.','Reload the scene.'],
text:['Select the blue item.','Tap Right.','Append Mint to the name and undo the text.','Undo with no more text edits.','Redo the text edit.','Click the blue item and undo.','Redo the movement.']};
let step=0;
function drawSteps(t=0){
 const mode=$('method').value, actions=cues[mode],rec=records[index];
 step=t;
 $('cue').textContent=actions[step];
 $('counter').textContent=(step+1)+' of '+actions.length;
 $('prevStep').disabled=!step;
 $('nextStep').textContent=step===actions.length-1?'Start over':'Next step';
 $('steps').replaceChildren();
 for(let i=0;i<2;i++){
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
