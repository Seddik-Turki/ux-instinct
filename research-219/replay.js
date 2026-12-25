let step=0;
function drawSequence(){
 const mode=$('method').value, type=mode.includes('chat')?'chat':'the design brief';
 $('story').textContent='Type Amber 715 in '+type+' for Dune. Immediately switch to Sea Glass and type Violet 826. Try '+(mode.endsWith('keys')?'keyboard shortcuts':'browser history commands')+'.';
 $('move').textContent=(step+1)+' / 8 · '+['Second edit','Undo','Undo again','Redo','Redo again','Back to Dune','Reopen Dune','Reopen Sea Glass'][step];
 const offline=mode.startsWith('handoff'), count=(mode==='unfinished'||mode.startsWith('pending'))?4:(offline||mode.startsWith('mixed'))?5:['sentkeys','sentbrowser','departure','chatfirst','editorfirst'].includes(mode)?6:8;
 const headings=offline?['Side','Draft','First in chat','Next posted?']:['Side','Project','Content','Focused?'];
 $('replay').querySelectorAll('th').forEach((c,i)=>c.textContent=headings[i]);
 $('explain').textContent=offline?'Look for one copy of Signal 419 after reconnecting. Next paragraph should remain private.':'Original means the starting design brief or an empty draft. Focus is scored during steps 1–5. Use the left and right arrows on a step button.';
 if(offline){
 $('story').textContent='Send Signal 419 offline. '+(mode==='handoffWait'?'Wait 150 ms. ':'Immediately ')+'Type Next paragraph without another click. Close and reopen the app, reconnect and reopen again.';
 $('move').textContent=(step+1)+' / 5 · '+['Before Send',mode==='handoffWait'?'Type after 150 ms':'Type immediately','Reopen','Reconnect','Reopen again'][step];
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
  $('story').textContent='Type Signal 419 in Dune chat and edit its design brief. Without pressing Save or Send, switch to Sea Glass and back. Close and reopen.';
  $('move').textContent=(step+1)+' / 4 · '+['Edit Dune','Switch to Sea Glass','Return to Dune','Reopen Dune'][step];
  $('explain').textContent='Different means a distinct design brief with no Dune marker. Original means the initial Dune text. A prompt pauses the check. This extra scenario is scored separately.';
 }
 if(['chatfirst','editorfirst'].includes(mode)){
  $('replay').querySelectorAll('th').forEach((c,i)=>c.textContent=['Side','Tab','Design brief','Draft'][i]);
  $('story').textContent='Open Dune in two tabs. Edit the design brief in one. Type Signal 419 in the other. Save the design brief if offered. Close '+(mode==='chatfirst'?'chat':'the editor')+' first, close the other tab and reopen.';
  $('move').textContent=(step+1)+' / 6 · '+['Edit design brief','Draft message','Return to editor','After Save','Check chat','Reopen'][step];
  $('explain').textContent='Tabs can display different drafts. Check whether the saved design brief and unsent chat both survive on reopen.';
 }
 if(mode==='departure'){
 $('replay').querySelectorAll('th').forEach((c,i)=>c.textContent=['Side','Project','Draft','Sent / edit'][i]);
 $('story').textContent='Edit Dune offline. Send Signal 419 and start Amber 715. Switch to Sea Glass. Type Violet 826, close immediately and restart.';
 $('explain').textContent='Sent counts Signal 419 in this project’s conversation. Edit shows whether the edited Dune design brief is present. Expect 1 / Yes in Dune and 0 / No in Sea Glass.';
 $('move').textContent=(step+1)+' / 6 · '+['Enter Sea Glass','Restart','Reconnect','Return to Dune','Restart again','Check Sea Glass'][step];
 }
 if(mode.startsWith('visit')){
  $('story').textContent='Edit '+type+' in Dune, then Sea Glass. Switch back and use '+(mode.endsWith('keys')?'shortcuts':'browser commands')+' to undo and redo each project’s own edit.';
  $('move').textContent=(step+1)+' / 8 · '+['Return to Dune','Undo first','Redo first','Return to Sea Glass','Undo second','Redo second','Check Dune','Check Sea Glass'][step];
  $('explain').textContent='First means Dune (Amber 715). Second means Sea Glass (Violet 826). An unchanged marker after Undo can mean history was lost. Original means the field matches its starting text.';
 }
 if(mode.startsWith('mixed')){
  $('replay').querySelectorAll('th').forEach((c,i)=>c.textContent=['Side','Design brief','Chat draft','Focus'][i]);
  $('story').textContent='Edit the design brief, type Signal 419 in chat, then return to the design brief. Use '+(mode.endsWith('keys')?'keyboard shortcuts':'browser commands')+' to undo and redo each field.';
  $('move').textContent=(step+1)+' / 5 · '+['Edit both','Undo design brief','Undo chat','Redo design brief','Redo chat'][step];
  $('explain').textContent='Only the named field should change. After Undo design brief the chat draft should still say Signal 419. Focus shows whether the cursor stayed in the intended field.';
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
