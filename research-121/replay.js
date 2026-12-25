let step=0;
function drawSequence(){
 const mode=$('method').value;
 const actions=['Both edits entered','Undo in notes','Undo in chat','Redo in notes','Redo in chat'];
 $('move').textContent=(step+1)+' / 5 · '+actions[step];
 $('backStep').disabled=step===0;
 $('forwardStep').textContent=step===4?'Start over':'Next step';
 const table=$('frames');table.replaceChildren();
 for(let j=0;j<2;j++){
  const rows=records[index].samples[j===sides[index]?1:0][mode],now=rows[step],last=rows[Math.max(0,step-1)];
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
$('forwardStep').onclick=()=>{step=(step+1)%5;drawSequence()};
