let step=0;
function drawSequence(){
 const mode=$('method').value;
 const actions=['Start',mode==='hold'?'Hold Right':'Tap Right','Undo','Drag left',mode==='commit'?'Release':mode==='blur'?'Focus lost and released':'Escape and release','Redo','Undo','Redo again']
 $('story').textContent=mode==='hold'?'Hold Right for seven steps, release and undo once. Cancel the next drag and redo. Look for the entire keyboard move.':mode==='commit'?'A completed drag replaces the redo path. Redo should leave the new position intact.':'First verify that Undo returned the kiln to its starting point. Cancelling a drag should keep the original arrow move available for Redo.'
 $('metric1').textContent='Kiln X'
 $('metric2').textContent='Kiln Z'
  $('move').textContent=(step+1)+' / 8 · '+actions[step];
 $('backStep').disabled=step===0;
 $('forwardStep').textContent=step===7?'Start over':'Next step';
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
$('forwardStep').onclick=()=>{step=(step+1)%8;drawSequence()};




