let step=0;
function drawSequence(){
 const mode=$('method').value, offline=mode==='offline';
 $('fieldLabel').textContent=mode==='focus'?'Chat focus':'Description';
 const names=mode==='focus'?['Type Signal 419','Click Send','Type Pine 826 immediately','Press ← then Shift + ←','Close and reopen']:mode==='repeat'?['First send','Retype and send again','Begin the next draft','Reconnect','Go offline again','Reconnect again','Close and reopen']:offline?['Type Signal 419','Send offline','Start Pine 826','Switch to another collection','Return to the first collection','Reload','Reconnect']:['Type Signal 419','Send in the first tab','Start Pine 826','Edit in the second tab','Close both and reopen'];
 const count=names.length;
 $('story').textContent=mode==='focus'?'Click Send online and start typing again after 100 ms without clicking the field. Check where the new draft lands and whether it survives reopening.':mode==='repeat'?'While offline, send Signal 419 twice on purpose. Start Pine 826. Two reconnects should leave two copies and the draft.':offline?'Edit the description and go offline. Send one message and begin a second draft. Check both after switching collections and reloading.':'Open two tabs on the same collection. Use chat in the first and edit the description in the second. Check what survives when both tabs close.';
 $('move').textContent=(step+1)+' / '+count+' · '+names[step];
 $('backStep').disabled=step===0;
 $('forwardStep').textContent=step===count-1?'Start over':'Next step';
 const table=$('frames');table.replaceChildren();
 for(let j=0;j<2;j++){
  const rows=records[index].runs[j===sides[index]?1:0][mode], tr=table.insertRow();
  tr.insertCell().textContent=labels[j];
  rows[step].forEach((value,i)=>{let c=tr.insertCell();c.textContent=value||'Empty';if(step&&value!==rows[step-1][i])c.className='changed'})
 }
}
$('method').onchange=()=>{step=0;drawSequence()};
$('backStep').onclick=()=>{step=Math.max(0,step-1);drawSequence()};
$('forwardStep').onclick=()=>{step=(step+1)%records[index].runs[0][$('method').value].length;drawSequence()};

$('replay').addEventListener('keydown',e=>{
 if(e.defaultPrevented||e.altKey||e.ctrlKey||e.metaKey||e.shiftKey||e.isComposing||!['backStep','forwardStep'].includes(e.target.id)||!['ArrowLeft','ArrowRight'].includes(e.key))return;
 e.preventDefault();
 const end=records[index].runs[0][$('method').value].length-1;
 const next=Math.max(0,Math.min(end,step+(e.key==='ArrowRight'?1:-1)));
 if(next===step)return;
 step=next;drawSequence();
 if(!step)$('forwardStep').focus({preventScroll:true});
});
