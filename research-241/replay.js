let step=0;
function drawSequence(){
 const mode=$('method').value, count=7, pending=mode==='pending';
 const middle={plain:'Leave the brief alone.',same:'Open the brief and leave it unchanged.',changed:'Edit the brief.',pending:'Edit the brief.'}[mode];
 $('story').textContent='Type Signal 419 in chat. '+(pending?'Undo the draft. ':'')+middle+(mode==='plain'?'':' Save where offered.')+' Test the history in chat.';
 $('move').textContent=(step+1)+' / 7 · '+['Type in chat',pending?'Undo draft':'Before test',mode==='plain'?'Wait':'After brief',pending?'Redo':'Undo',pending?'Undo':'Redo',pending?'Redo again':'Final draft','Reopen'][step];
 $('explain').textContent='The message should remain private. Gold marks changes. Use Left and Right while a replay button has focus.';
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
