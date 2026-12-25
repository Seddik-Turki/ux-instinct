let step=0;
const replayHelp=$('explain').textContent;
function drawSequence(){
 const mode=$('method').value, confirm=mode.endsWith('confirm');
 $('story').textContent='Start composing Japanese text in tab one. Replace the draft in tab two. '+(confirm?'Confirm the text in tab one. Check whether both edits survive.':'Cancel in tab one. Check whether Remote 427 survives.');
 $('move').textContent=(step+1)+' / '+(confirm?6:5)+' · '+['Before composition','While composing','Second tab edits',confirm?'Confirmed':'Cancelled','Reopened','Retrieve alternate'][step];
 const editing=mode==='keys'||mode==='browser';
 const labelsForFields=editing?['Version','Essay','Chat draft','Focus stayed?']:['Version','First tab','Second tab','Found in storage'];
 $('replay').querySelectorAll('th').forEach((cell,i)=>cell.textContent=labelsForFields[i]);
 $('explain').textContent=editing?'Focus should stay in the editor where the command was issued. Only that editor should change. A modal editor prevents the two fields being used together.':replayHelp;
 if(editing){
  $('story').textContent='Edit the programme essay. Type Signal 419 in chat. Return to the essay and use '+(mode==='keys'?'keyboard shortcuts':'browser commands')+' to undo and redo in each field.';
  $('move').textContent=(step+1)+' / 5 · '+['Both edited','Undo essay','Undo chat','Redo essay','Redo chat'][step];
 }
 if(mode==='handoff'){
  $('replay').querySelectorAll('th').forEach((cell,i)=>cell.textContent=['Version','Draft','First in chat','Next in chat?'][i]);
  $('story').textContent='Queue Signal 419 offline. Immediately type Need 2 reels without clicking, then close the tab. Check the new draft when reopening and reconnecting.';
  $('move').textContent=(step+1)+' / 5 · '+['Before Send','Type next draft','Reopen','Reconnect if needed','Reopen again'][step];
  $('explain').textContent='The first message should appear once after reconnecting. The next draft should still be editable and stay out of the transcript.';
 }
 if(mode==='repeat'){
  $('replay').querySelectorAll('th').forEach((cell,i)=>cell.textContent=['Version','Action','In chat','Draft'][i]);
  $('story').textContent='Go offline and queue Repeat 508. Clear the composer and retype the same message. Queue it again. After reconnecting and reopening, look for two copies.';
  $('move').textContent=(step+1)+' / 5 · '+['First message','Type again','Second attempt','Online','Reopened'][step];
  $('explain').textContent='The count covers matching text in the conversation. Items shown only in the outbox are excluded. A dash means the value was not sampled.';
 }
 $('backStep').disabled=step===0;
 $('forwardStep').textContent=step===(confirm?5:4)?'Start over':'Next step';
 const table=$('frames');table.replaceChildren();
 for(let j=0;j<2;j++){
  const rows=records[index].samples[j===sides[index]?1:0][mode], tr=table.insertRow();
  tr.insertCell().textContent=labels[j];
  rows[step].forEach((value,i)=>{let c=tr.insertCell();c.textContent=value||'Empty';if(step&&value!==rows[step-1][i])c.className='changed'})
 }
}
$('method').onchange=()=>{step=0;drawSequence()};
$('backStep').onclick=()=>{step=Math.max(0,step-1);drawSequence()};
$('forwardStep').onclick=()=>{step=(step+1)%($('method').value==='confirm'?6:5);drawSequence()};

