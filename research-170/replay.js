let step=0;
function drawSequence(){
 const mode=$('method').value;
 const [story,first,second,...actions]={
 typing:['Send Signal 419. After 400 ms type Iris 174 without another click. Reconnect the offline version.','Online','Offline','After Send','Type Iris 174','Settled draft','Copies sent'],
 edge:['Send Violet, then type Terracotta. Undo until empty and try one extra Undo. Redo should restore the last unit removed, which may be one letter or a whole word.','Expected','Actual','Undo count','At empty','Extra Undo','Redo'],
 cycle:['Type Signal 419 and send it. Type Iris 174 one key at a time. Undo once or twice, then redo. Look at what returns to the composer.','One Undo','Two Undos','New draft','First Undo','Second Undo','Redo'],
 history:['Send Signal 419. Enter Iris 174 as a single edit. Undo twice, then redo. Watch for sent text returning.','Keys','Browser','New draft','Undo','Undo again','Redo'],
 choice:['After sending, immediately type Dahlia 386 or click the script first and type there.','Chat','Script','Text entered','Field focused','Chat draft','Copies sent'],
 edits:['With a chat draft present, edit the script and use native history. Then save and switch shows.','Action','Both intact','Undo','Redo','Save','Return'],
 recovery:['Check the saved script and draft after reopening. In the second test two tabs edited different fields.','Source','Kept','Script','Draft','Script','Draft'],
 queue:['Send Signal 419 while offline and type Orchid 792. Reconnect twice, then reopen.','Draft','Delivery','Send','Type again','Reconnect','Reopen'],
 close:['Offline, send Ready 846 twice in Dawn, send Again 325 once in B Side, and type Pending 702 in B Side. Close, reopen and reconnect. Counts show Ready / Again.','Counts','Draft','B Side before close','B Side on reopen','Dawn final','B Side final'],
 interkeys:['Edit the script, type Signal 419 in chat, then focus the script. Use keyboard undo in the script and chat in turn, then redo each.','Script','Draft','Undo script','Undo chat','Redo script','Redo chat'],
 interbrowser:['Edit the script and type Signal 419 in chat. Run the browser Undo command with the script focused, then in chat. Redo both.','Script','Draft','Undo script','Undo chat','Redo script','Redo chat'],
 keyboard:['Tab to a move control. Use Down or Alt+Down on a handle or Enter on a move button. Check for a changed order, focus still on a control and a saved move on reopen.','Action','Passed','Reach by Tab','Move first segment','Focus retained','Order saved'],
 rundown:['Change the script and start a chat draft. Move the first segment and reopen. The last step shows whether the order changed and stayed changed.','Script / Moved','Draft / Kept','Before moving','After moving','Reopened','Order changed / saved'],
 stale:['Start Cuttings 305 in tab one. Replace it with Seedlings 743 in tab two. Close tab two, switch shows and reopen.','First tab','Second tab','Open','Replace','Close','B Side / Dawn']
 }[mode];
 $('story').textContent=story;
 $('metric1').textContent=first;
 $('metric2').textContent=second;
 $('move').textContent=(step+1)+' / 4 · '+actions[step];
 $('backStep').disabled=step===0;
 $('forwardStep').textContent=step===3?'Start over':'Next step';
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
$('forwardStep').onclick=()=>{step=(step+1)%4;drawSequence()};


