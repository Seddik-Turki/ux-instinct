let step=0;
function drawSequence(){
 const mode=$('method').value, type=mode.includes('chat')?'chat':'the sound brief';
 $('story').textContent='Type Amber 715 in '+type+' for Night Ferry. Immediately switch to Footfall and type Violet 826. Try '+(mode.endsWith('keys')?'keyboard shortcuts':'browser history commands')+'.';
 $('move').textContent=(step+1)+' / 8 · '+['Second edit','Undo','Undo again','Redo','Redo again','Back to Night Ferry','Reopen Night Ferry','Reopen Footfall'][step];
 const offline=mode.startsWith('handoff'), count=(mode==='unfinished'||mode.startsWith('pending'))?4:(offline||mode==='intentional'||mode.startsWith('mixed'))?5:['sentkeys','sentbrowser','departure','chatfirst','editorfirst'].includes(mode)?6:8;
 const headings=offline?['Side','Draft','First in chat','Next posted?']:['Side','Project','Content','Focused?'];
 $('replay').querySelectorAll('th').forEach((c,i)=>c.textContent=headings[i]);
 $('explain').textContent=offline?'Look for one copy of Signal 419 after reconnecting. Next paragraph should remain private.':'Original means the starting sound brief or an empty draft. Focus is scored during steps 1–5. Use the left and right arrows on a step button.';
 if(offline){
 $('story').textContent='Send Signal 419 offline. '+(mode==='handoffWait'?'Wait 150 ms. ':'Immediately ')+'Type Next paragraph without another click. Close and reopen the app, reconnect and reopen again.';
 $('move').textContent=(step+1)+' / 5 · '+['Before Send',mode==='handoffWait'?'Type after 150 ms':'Type immediately','Reopen','Reconnect','Reopen again'][step];
 }
 if(mode==='intentional'){
  $('replay').querySelectorAll('th').forEach((c,i)=>c.textContent=['Side','Draft','Copies','Draft visible in log?'][i]);
  $('story').textContent='Send Signal 419 twice on purpose while offline. Type Private 903, reconnect twice and reopen.';
  $('move').textContent=(step+1)+' / 5 · '+['First send','Second send','Reconnect','Reconnect again','Reopen'][step];
  $('explain').textContent='Before each new message the test replaces any leftover text. Expect two copies after reconnecting and an unsent draft.';
 }
 if(mode.startsWith('pending')){
  $('replay').querySelectorAll('th').forEach((c,i)=>c.textContent=['Side','Draft','Sent copies','Timer held?'][i]);
  $('story').textContent='Send Signal 419 '+mode.slice(7)+'. Hold timers started by the click, type Next paragraph, then release them and reopen.';
  $('move').textContent=(step+1)+' / 4 · '+['After click','While typing','After release','Reopen'][step];
  $('explain').textContent='Timer held means at least one timer became due before typing finished. It may be unrelated to delivery. No means ordinary typing. This extra test uses an instrumented session.';
 }
 if(mode.startsWith('sent')){
  $('replay').querySelectorAll('th').forEach((c,i)=>c.textContent=['Side','Draft','Sent copies','Focus'][i]);
  $('story').textContent='Send Signal 419 online. Click into the composer and type Amber 715. Undo twice then redo twice via '+(mode==='sentkeys'?'keyboard shortcuts.':'browser commands.');
  $('move').textContent=(step+1)+' / 6 · '+['After Send','Next draft','Undo','Undo again','Redo','Redo again'][step];
  $('explain').textContent='Only the new draft should be editable through history. The sent text should stay in the transcript once.';
 }
 if(mode==='unfinished'){
  $('replay').querySelectorAll('th').forEach((c,i)=>c.textContent=['Side','Project','Design brief','Draft'][i]);
  $('story').textContent='Type Signal 419 in Night Ferry chat and edit its sound brief. Without pressing Save or Send, switch to Footfall and back. Close and reopen.';
  $('move').textContent=(step+1)+' / 4 · '+['Edit Night Ferry','Switch to Footfall','Return to Night Ferry','Reopen Night Ferry'][step];
  $('explain').textContent='Different means a distinct sound brief with no Night Ferry marker. Original means the initial Night Ferry text. A prompt pauses the check. This extra scenario is scored separately.';
 }
 if(['chatfirst','editorfirst'].includes(mode)){
  $('replay').querySelectorAll('th').forEach((c,i)=>c.textContent=['Side','Tab','Design brief','Draft'][i]);
  $('story').textContent='Open Night Ferry in two tabs. Edit the sound brief in one. Type Signal 419 in the other. Save the sound brief if offered. Close '+(mode==='chatfirst'?'chat':'the editor')+' first, close the other tab and reopen.';
  $('move').textContent=(step+1)+' / 6 · '+['Edit sound brief','Draft message','Return to editor','After Save','Check chat','Reopen'][step];
  $('explain').textContent='Tabs can display different drafts. Check whether the saved sound brief and unsent chat both survive on reopen.';
 }
 if(mode==='departure'){
 $('replay').querySelectorAll('th').forEach((c,i)=>c.textContent=['Side','Project','Draft','Sent / edit'][i]);
 $('story').textContent='Edit Night Ferry offline. Send Signal 419 and start Amber 715. Switch to Footfall. Type Violet 826, close immediately and restart.';
 $('explain').textContent='Sent counts Signal 419 in this project’s conversation. Edit shows whether the edited Night Ferry sound brief is present. Expect 1 / Yes in Night Ferry and 0 / No in Footfall.';
 $('move').textContent=(step+1)+' / 6 · '+['Enter Footfall','Restart','Reconnect','Return to Night Ferry','Restart again','Check Footfall'][step];
 }
 if(mode.startsWith('visit')){
  $('story').textContent='Edit '+type+' in Night Ferry, then Footfall. Switch back and use '+(mode.endsWith('keys')?'shortcuts':'browser commands')+' to undo and redo each project’s own edit.';
  $('move').textContent=(step+1)+' / 8 · '+['Return to Night Ferry','Undo first','Redo first','Return to Footfall','Undo second','Redo second','Check Night Ferry','Check Footfall'][step];
  $('explain').textContent='First means Night Ferry (Amber 715). Second means Footfall (Violet 826). An unchanged marker after Undo can mean history was lost. Original means the field matches its starting text.';
 }
 if(mode.startsWith('mixed')){
  $('replay').querySelectorAll('th').forEach((c,i)=>c.textContent=['Side','Design brief','Chat draft','Focus'][i]);
  $('story').textContent='Edit the sound brief, type Signal 419 in chat, then return to the sound brief. Use '+(mode.endsWith('keys')?'keyboard shortcuts':'browser commands')+' to undo and redo each field.';
  $('move').textContent=(step+1)+' / 5 · '+['Edit both','Undo sound brief','Undo chat','Redo sound brief','Redo chat'][step];
  $('explain').textContent='Only the named field should change. After Undo sound brief the chat draft should still say Signal 419. Focus shows whether the cursor stayed in the intended field.';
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
