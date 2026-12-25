let step=0;
function drawSequence(){
 const mode=$('method').value;
 const actions=mode==='persist'?['Select piano','Tap Right','Undo','Redo','Preview drag','Escape','Release pointer','Reload']:mode==='two'?['Start','First finger drags','Second lands','Second moves','First moves again','Release both','Undo','Redo']:mode==='touch'?['Start','Drag piano','Touch cancelled','Drag again','Release','Undo','Redo','Settled']:['Piano selected','Hold Right',mode==='switch'?'Overhead · select sofa':'Select sofa','Tap Right','Undo sofa','Undo piano','Redo piano','Redo sofa']
 $('story').textContent=mode==='persist'?'Move the piano one step, undo and redo. Start a new drag and cancel it. After reloading, compare the piano with the position at Redo.':mode==='two'?'Drag with one finger. Place a second finger nearby and move it alone. Only the first finger should move the piano. Release both, undo and redo.':mode==='touch'?'At phone width, start dragging the piano. Cancel the touch, then drag again and release. Check whether the second move can be undone and redone.':'Hold Right for five keydowns, release, then move a second object. The first Undo should restore the sofa alone. The second should restore the piano in one step.'
 $('metric1').textContent='Piano'
 $('metric2').textContent='Sofa'
  $('move').textContent=(step+1)+' / 8 · '+actions[step];
 $('backStep').disabled=step===0;
 $('forwardStep').textContent=step===7?'Start over':'Next step';
 const table=$('frames');table.replaceChildren();
 for(let j=0;j<2;j++){
  const rows=records[index].samples[j===sides[index]?1:0][$('method').value],now=rows[step],last=rows[Math.max(0,step-1)];
  const tr=table.insertRow();
  tr.insertCell().textContent=labels[j];
  for(let i=0;i<3;i++){
   const cell=tr.insertCell();
   cell.textContent=now[i]||'Empty';
   if(now[i]!==last[i])cell.className='changed'
  }
 }
}
$('method').onchange=()=>{step=0;drawSequence()};
$('backStep').onclick=()=>{step=Math.max(0,step-1);drawSequence()};
$('forwardStep').onclick=()=>{step=(step+1)%8;drawSequence()};




