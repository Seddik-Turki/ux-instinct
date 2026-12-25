let step=0;
function drawSequence(){
 const mode=$('method').value,count=records[index].samples[0][mode].length;
 const heads=document.querySelectorAll('#replay th');
 const titles=count===6?['Document',step===5?'Field':'Selection',step===5?'Restored':'Focus']:['Draft','Signal 419','Notes'];
 titles.forEach((text,i)=>heads[i+1].textContent=text);
 $('story').textContent='Type Signal 419 and open a second tab. Send '+mode+' in the first tab and start Pine 826. Edit notes in the second tab and close the writer first.';
 $('move').textContent=(step+1)+' / 8 · '+['Start a draft','Second tab opens','Writer sends','Writer types again','Second tab before saving','Close both and reopen',mode==='offline'?'Reconnect and check notes':'Check message and notes','Switch project'][step];
 $('explain').textContent='Gold marks changes, including tab switches. In chat means one visible copy without a queue label. Use ← and → on replay buttons.';
 if(count===5){
  $('story').textContent='Open two tabs with a draft. '+(mode==='clear'?'Erase it.':'Type Signal 580 instead.')+' Save notes in the other tab and close both.';
  $('move').textContent=(step+1)+' / 5 · '+['Write draft','Second tab opens','Change draft','Second tab before edit','Reopen'][step];
 }
 if(count===6){
  $('story').textContent='Select Pollen. '+(mode==='chat'?'Type Signal 419 in another tab.':'Leave another tab idle.')+' Replace the word with Willow. Undo, redo and save.';
  $('move').textContent=(step+1)+' / 6 · '+['Select','Return','Replace','Undo','Redo','Reopen'][step];
 }
 $('backStep').disabled=step===0;
 $('forwardStep').textContent=step===count-1?'Start over':'Next step';
 const table=$('frames');table.replaceChildren();
 for(let j=0;j<2;j++){
  const rows=records[index].samples[j===sides[index]?1:0][mode], tr=table.insertRow();
  tr.insertCell().textContent=labels[j];
  rows[step].forEach((value,i)=>{let c=tr.insertCell();c.textContent=value||'Empty';if(step&&value!==rows[step-1][i])c.className='changed'})
 }
}
$('method').onchange=()=>{step=0;drawSequence()};
$('backStep').onclick=()=>{step=Math.max(0,step-1);drawSequence()};
$('forwardStep').onclick=()=>{step=(step+1)%records[index].samples[0][$('method').value].length;drawSequence()};

$('replay').addEventListener('keydown',e=>{
 if(e.defaultPrevented||e.altKey||e.ctrlKey||e.metaKey||e.shiftKey||e.isComposing||!['backStep','forwardStep'].includes(e.target.id)||!['ArrowLeft','ArrowRight'].includes(e.key))return;
 e.preventDefault();
 const end=records[index].samples[0][$('method').value].length-1;
 const next=Math.max(0,Math.min(end,step+(e.key==='ArrowRight'?1:-1)));
 if(next===step)return;
 step=next;drawSequence();
 if(!step)$('forwardStep').focus({preventScroll:true});
});
