let step=0;
function drawSequence(){
 const mode=$('method').value;
 const actions=['Kiln selected','Hold Right',mode==='switch'?'Overhead · select workbench':'Select workbench','Tap Right','Undo workbench','Undo kiln','Redo kiln','Redo workbench']
 $('story').textContent='Hold Right for five keydowns, release, then move a second object. The first Undo should restore the workbench alone. The second should restore the kiln in one step.'
 $('metric1').textContent='Kiln'
 $('metric2').textContent='Bench'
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




