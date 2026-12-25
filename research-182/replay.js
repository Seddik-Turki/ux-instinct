let step=0;
function drawSequence(){
 const mode=$('method').value, confirm=mode.endsWith('confirm');
 $('story').textContent='Type Demo 910 in '+(mode.startsWith('chat')?'chat':'the liner notes')+'. Start composing Japanese text, '+(confirm?'confirm the final words':'cancel the composition')+' and reopen. Check that '+(confirm?'only the confirmed version returns.':'the original edit survives.');
 $('move').textContent=(step+1)+' / 4 · '+['Before composition','While composing',confirm?'Confirmed':'Cancelled','Reopened'][step];
 $('backStep').disabled=step===0;
 $('forwardStep').textContent=step===3?'Start over':'Next step';
 const table=$('frames');table.replaceChildren();
 for(let j=0;j<2;j++){
  const rows=records[index].samples[j===sides[index]?1:0][mode], tr=table.insertRow();
  tr.insertCell().textContent=labels[j];
  rows[step].forEach((value,i)=>{let c=tr.insertCell();c.textContent=value||'Empty';if(step&&value!==rows[step-1][i])c.className='changed'})
 }
}
$('method').onchange=()=>{step=0;drawSequence()};
$('backStep').onclick=()=>{step=Math.max(0,step-1);drawSequence()};
$('forwardStep').onclick=()=>{step=(step+1)%4;drawSequence()};

