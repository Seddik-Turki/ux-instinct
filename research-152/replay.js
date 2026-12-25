let step=0;
function drawSequence(){
 const mode=$('method').value;
 const actions=mode==='swap'?['Start','Hold Right on kiln','Select bench, repeat and release','New Right tap','Undo tap','Undo hold']:['Start',mode==='key'?'Hold Right':'Drag','Focus leaves','Focus returns',mode==='key'?'Repeat Right':'Move again','Release']
 $('story').textContent=mode==='swap'?'Follow both objects as selection changes. The held key should stop until a fresh press.':mode==='key'?'Keep completed arrow steps. Watch for additional movement from the same held key after returning to the list.':'A drag interrupted before release should restore the original coordinates and stay cancelled.';
 $('metric1').textContent=mode==='swap'?'Kiln':'Kiln X';
 $('metric2').textContent=mode==='swap'?'Bench':'Kiln Z';
  $('move').textContent=(step+1)+' / 6 · '+actions[step];
 $('backStep').disabled=step===0;
 $('forwardStep').textContent=step===5?'Start over':'Next step';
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
$('forwardStep').onclick=()=>{step=(step+1)%6;drawSequence()};



