let step=0;
function drawSequence(){
 const mode=$('method').value;
 const actions=['Start','Hold Right','Release and return','Tap Right','Undo tap','Undo hold','Redo hold','Redo tap']
 $('story').textContent=mode==='normal'?'Hold Right for five keydowns, release, then tap Right. Undo twice, then redo twice.':'Hold Right, switch focus and release elsewhere. Select the kiln again. After one more tap, Undo should return to the position at step 3.'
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




