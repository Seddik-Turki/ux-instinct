let step=0;
function drawSequence(){
 const mode=$('method').value;
 const actions=['Start','Drag',{plain:'Wait',right:'Right',undo:'Undo',escape:'Escape'}[mode],'Continue moving','Release','Undo','Redo']
 $('story').textContent='Watch for jumps. A completed drag should take one Undo. Escape should cancel it and leave no new history.';
  $('metric1').textContent='X';
 $('metric2').textContent='Z';
 $('move').textContent=(step+1)+' / 7 · '+actions[step];
 $('backStep').disabled=step===0;
 $('forwardStep').textContent=step===6?'Start over':'Next step';
 const table=$('frames');table.replaceChildren();
 for(let j=0;j<2;j++){
  const rows=records[index].samples[j===sides[index]?1:0][$('method').value],now=rows[step],last=rows[Math.max(0,step-1)];
  const tr=table.insertRow();
  tr.insertCell().textContent=labels[j];
  for(let i=0;i<2;i++){
   const cell=tr.insertCell();
   cell.textContent=now[i]||'Empty';
   if(now[i]!==last[i])cell.className='changed'
  }
 }
}
$('method').onchange=()=>{step=0;drawSequence()};
$('backStep').onclick=()=>{step=Math.max(0,step-1);drawSequence()};
$('forwardStep').onclick=()=>{step=(step+1)%7;drawSequence()};



