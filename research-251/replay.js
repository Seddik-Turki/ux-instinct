let step=0;
function drawSequence(){
 const mode=$('method').value,count=6;
 $('story').textContent='Select Pollen in the notes. '+(mode==='chat'?'Type Signal 419 in chat in a second tab.':'Visit a second tab without typing.')+' Return to the notes and type Willow without clicking.';
 $('move').textContent=(step+1)+' / 6 · '+['Select a word','Return from second tab','Replace selection','Undo','Redo','Save, close both and reopen'][step];
 $('explain').textContent='The document label checks the entire text. Gold marks changes. Use ← and → on the replay buttons.';
 const headers=document.querySelectorAll('#replay th');
 headers[2].textContent=step===5?'Field':'Selection';
 headers[3].textContent=step===5?'Restored':'Focused?';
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
