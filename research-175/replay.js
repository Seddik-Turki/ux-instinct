let step=0;
function drawSequence(){
 const mode=$('method').value;
 const actions=['Start','Rename',mode==='hold'?'Hold Right':'Tap Right','Focus title','Undo title','Undo move','Redo title','Redo move and check title']
 $('story').textContent='Append Fine to the layout name. Move the kiln. Return to the name and undo there first. Then undo the movement from the equipment list. Redo both in the same order.'
 $('metric1').textContent='Title'
 $('metric2').textContent='Kiln X, Z'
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




