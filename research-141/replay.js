let step=0;
function drawSequence(){
 const mode=$('method').value;
 const actions=['Start','Hold Right',mode==='hold'?'Select bench':'Release and select bench',mode==='hold'?'Repeat and release':'Wait','Fresh Right','Undo','Undo again','Redo','Redo again']
 $('story').textContent='Compare how each app handles a held key when selection changes. Check the second object before the fresh tap and whether two Undos restore both.';
 $('metric1').textContent='Kiln X';
 $('metric2').textContent='Bench X';
  $('move').textContent=(step+1)+' / 9 · '+actions[step];
 $('backStep').disabled=step===0;
 $('forwardStep').textContent=step===8?'Start over':'Next step';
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
$('forwardStep').onclick=()=>{step=(step+1)%9;drawSequence()};



