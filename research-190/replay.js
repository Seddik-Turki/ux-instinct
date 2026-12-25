let step=0;
function drawSequence(){
 const mode=$('method').value;
 const actions=['Select piano','Right × 4','Left × 4 to return','Up × 4','Down × 4 to return','Left × 4','Right × 4 to return','Down × 4','Up × 4 to return']
 $('story').textContent='Compare the key with the direction of movement. The opposite key should return the piano to the same stage position.'
 $('metric1').textContent='Direction'
 $('metric2').textContent='Δ X, Y'
  $('move').textContent=(step+1)+' / 9 · '+actions[step];
 $('backStep').disabled=step===0;
 $('forwardStep').textContent=step===8?'Start over':'Next step';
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
$('forwardStep').onclick=()=>{step=(step+1)%9;drawSequence()};




