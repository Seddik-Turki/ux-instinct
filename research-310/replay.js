const cues={reload:['Starting pavilion.','Move the planter, then release.','Reload after release. Did the move survive?','Start another drag. Keep holding.','Reload while still dragging. Which position came back?']};
cues.hold=['Click the blue planter.','Press and hold Right.','First repeat. Keep holding.','Second repeat.','Third repeat. Release Right.','Tap Right separately.','Undo the separate tap.','Undo the entire hold.','Redo the hold.','Redo the tap.'];
cues.interrupt=[...cues.hold.slice(0,4),'Third repeat. Keep holding.','Focus a different frame. Release Right there.','Return focus to the scene.',...cues.hold.slice(5)];
cues.reopen=['Select the planter.','Hold Right for four moves.','Leave the scene and release Right in another frame.','Return to the scene.','Reload. Did the last movement survive?'];
cues.row=['Starting scene.','Click Iris in the inventory.','Tap Right once.','Undo.','Redo.'];
const presets=['Front','Right','Back','Left'];
for(const v of presets)cues[v]=[v+' view. Select the blue planter.',v+' view after four taps on Right. Which way did it move on screen?'];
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
  const failed=rec.trace[Number(i===sides[index])].failed;
  const key=presets.includes(mode)?['before','after'][step]:mode!=='reload'?null:['start','saved','first','preview','returned'][step];
  if(key){
   const img=new Image(),group=document.createElement('div');
   group.append(document.createTextNode('Side '+'AB'[i]));const zoom=document.createElement('button');zoom.style.cssText='width:100%;padding:0;border:0;background:transparent;cursor:zoom-in';zoom.append(img);
   zoom.onclick=()=>{const dialog=$('zoomShot');dialog.querySelector('img').src=img.src;dialog.showModal()};
   group.append(zoom);
   img.style.cssText='display:block;max-width:100%;height:auto';
   img.alt='Recorded viewport '+'AB'[i];img.src='data:image/jpeg;base64,'+rec.trace[Number(i===sides[index])].images[failed?'initial':mode+key];
   $('pictures').append(group);
  }
  const tr=$('steps').insertRow(), trace=rec.trace[Number(i===sides[index])][mode];
  tr.insertCell().textContent=labels[i]+(mode==='tab'&&!rec.trace[Number(i===sides[index])].reached?' · missed':'');
  if(failed||!trace){const c=tr.insertCell();c.colSpan=3;c.textContent='Action unavailable in this app';continue}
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
