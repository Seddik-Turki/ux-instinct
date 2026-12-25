let step=0;
function drawSequence(){
 const mode=$('method').value,count=6;
 $('story').textContent='Open the second editor '+(mode==='early'?'before':'after')+' the first adds Pollen at the start and drafts Signal 419. Append Cedar 852 in the second editor.';
 $('move').textContent=(step+1)+' / 6 · '+['First editor','Second editor','Append at end','Undo','Redo','Close both and reopen'][step];
 $('explain').textContent='Gold marks changes since the previous step. Each column shows the active tab. Try arrow keys on the replay buttons.';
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
