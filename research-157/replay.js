let step=0;
function drawSequence(){
 const mode=$('method').value;
 const [story,first,second,...actions]={
 typing:['Send Signal 419. After 400 ms type Iris 174 without another click. Reconnect the offline version.','Online','Offline','After Send','Type Iris 174','Settled draft','Copies sent'],
 edge:['Send Violet, then type Terracotta. Undo until empty and try one extra Undo. Redo should restore the last unit removed, which may be one letter or a whole word.','Expected','Actual','Undo count','At empty','Extra Undo','Redo'],
 cycle:['Type Signal 419 and send it. Type Iris 174 one key at a time. Undo once or twice, then redo. Look at what returns to the composer.','One Undo','Two Undos','New draft','First Undo','Second Undo','Redo'],
 history:['Send Signal 419. Enter Iris 174 as a single edit. Undo twice, then redo. Watch for sent text returning.','Keys','Browser','New draft','Undo','Undo again','Redo'],
 choice:['After sending, immediately type Dahlia 386 or click the wall label first and type there.','Chat','Wall label','Text entered','Field focused','Chat draft','Copies sent'],
 edits:['With a chat draft present, edit the label and use native history. Then save and switch exhibits.','Action','Both intact','Undo','Redo','Save','Return'],
 recovery:['Check the saved label and draft after reopening. In the second test two tabs edited different fields.','Source','Kept','Label','Draft','Label','Draft'],
 queue:['Send Signal 419 while offline and type Orchid 792. Reconnect twice, then reopen.','Draft','Delivery','Send','Type again','Reconnect','Reopen'],
 close:['Offline, send Ready 846 twice in Orbit, send Again 325 once in Loom, and type Pending 702 in Loom. Close, reopen and reconnect. Counts show Ready / Again.','Counts','Draft','Loom before close','Loom on reopen','Orbit final','Loom final'],
 stale:['Start Cuttings 305 in tab one. Replace it with Seedlings 743 in tab two. Close tab two, switch exhibits and reopen.','First tab','Second tab','Open','Replace','Close','Loom / Orbit']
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


