let step=0;
function drawSequence(){
 const mode=$('method').value, type=mode.includes('chat')?'chat':'the translation';
 $('story').textContent='Type Amber 715 in '+type+' for The Orchard. Immediately switch to Low Tide and type Violet 826. Try '+(mode.endsWith('keys')?'keyboard shortcuts':'browser history commands')+'.';
 $('move').textContent=(step+1)+' / 8 · '+['Second edit','Undo','Undo again','Redo','Redo again','Back to The Orchard','Reopen The Orchard','Reopen Low Tide'][step];
 const offline=mode==='handoff', count=offline?5:mode==='departure'?6:8;
 const headings=offline?['Version','Draft','First in chat','Next posted?']:['Version','Chapter','Content','Focused?'];
 $('replay').querySelectorAll('th').forEach((c,i)=>c.textContent=headings[i]);
 $('explain').textContent=offline?'Look for one copy of Signal 419 after reconnecting. Next paragraph should remain private.':'Original means the starting translation or an empty draft. Focus is scored during steps 1–5. Use the left and right arrows on a step button.';
 if(offline){
 $('story').textContent='Send Signal 419 offline and type Next paragraph without clicking. Close and reopen the app, reconnect and reopen again.';
 $('move').textContent=(step+1)+' / 5 · '+['Before Send','Type immediately','Reopen','Reconnect','Reopen again'][step];
 }
 if(mode==='departure'){
 $('replay').querySelectorAll('th').forEach((c,i)=>c.textContent=['Version','Chapter','Draft','Sent / edit'][i]);
 $('story').textContent='Edit The Orchard offline. Send Signal 419 and start Amber 715. Switch to Low Tide. Type Violet 826, close immediately and restart.';
 $('explain').textContent='Sent counts Signal 419 in this chapter’s conversation. Edit shows whether the edited Orchard translation is present. Expect 1 / Yes in The Orchard and 0 / No in Low Tide.';
 $('move').textContent=(step+1)+' / 6 · '+['Enter Low Tide','Restart','Reconnect','Return to The Orchard','Restart again','Check Low Tide'][step];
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
