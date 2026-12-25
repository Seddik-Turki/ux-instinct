let step=0;
function drawSequence(){
 const mode=$('method').value;
 const actions=mode==='key'?['Select piano','Hold Right','Lose focus','Refocus and tap Right','Undo tap','Undo hold','Redo hold','Redo tap']:['Select piano','Hold Right','Undo','Drag','escape'===mode?'Escape':'Lose focus','Release pointer','Redo','Undo again']
 $('story').textContent=mode==='key'?'Release Right outside the app after focus moves. Return to the piano and tap Right. The first Undo should remove just the tap.':'Undo a keyboard move. Drag the piano, cancel and release. Redo should bring back the keyboard move.'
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




