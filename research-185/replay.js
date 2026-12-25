let step=0;
function drawSequence(){
 const mode=$('method').value, confirm=mode.endsWith('confirm');
 $('story').textContent='Start composing Japanese text in tab one. Replace the draft in tab two. '+(confirm?'Confirm the text in tab one. Check whether both edits survive.':'Cancel in tab one. Check whether Remote 427 survives.');
 $('move').textContent=(step+1)+' / '+(confirm?6:5)+' · '+['Before composition','While composing','Second tab edits',confirm?'Confirmed':'Cancelled','Reopened','Retrieve alternate'][step];
 $('backStep').disabled=step===0;
 $('forwardStep').textContent=step===(confirm?5:4)?'Start over':'Next step';
 const table=$('frames');table.replaceChildren();
 for(let j=0;j<2;j++){
  const rows=records[index].samples[j===sides[index]?1:0][mode], tr=table.insertRow();
  tr.insertCell().textContent=labels[j];
  rows[step].forEach((value,i)=>{let c=tr.insertCell();c.textContent=value||'Empty';if(step&&value!==rows[step-1][i])c.className='changed'})
 }
}
$('method').onchange=()=>{step=0;drawSequence()};
$('backStep').onclick=()=>{step=Math.max(0,step-1);drawSequence()};
$('forwardStep').onclick=()=>{step=(step+1)%($('method').value==='confirm'?6:5);drawSequence()};

