let step=0;
function drawSequence(){
 const recipe=$('method').value==='recipe';
 const tabs=$('method').value==='tabs';
 const undo=['keyboard','native'].includes($('method').value);
 const arrows=$('method').value==='arrows';
 const size=$('method').value==='size';
 const mode=$('method').value,ime=mode==='ime',phone=mode==='phone',round=mode.startsWith('round'),sent=round||mode.startsWith('sent');
 const actions=ime?['Preedit privacy','Commit 港','Local storage','Reload']:phone?['390 px wide','360 px wide','320 px wide','Summary']:round?['Type new draft','Undo once','Redo','Undo notes']:sent?['Undo new draft','Undo again','Redo new draft','Undo notes']:size?['1280 × 860','1280 × 720','1280 × 600','Heights passed']:arrows?['Chat · Left','Quantity · Up','Quantity · Down','Price check']:undo?['Undo notes','Undo chat','Redo notes','Redo chat']:tabs?['Tab 2 · Before editing','Tab 1 · Save notes','Tab 2 · Type draft','Fresh tab · Reopen']:recipe?['Save notes','Increase quantity','Switch jobs and return','Close and reopen']:['Send offline','Type another draft','Reconnect twice','Close and reopen'];
 $('story').textContent=ime?'Compose みなと, confirm 港 and reload. Only the confirmed character should be saved. Notes and chat are tested separately.':phone?'Measure the horizontal page overflow at each phone width. A one-pixel tolerance covers rounding.':round?'After sending, type Iris 174 one character at a time. Undo once, then redo. Undoing notes should leave Iris 174 intact.':sent?'Edit notes. Send “Signal 419” and type “Iris 174”. Undo chat twice, redo once and undo notes. The sent message should stay out of the composer.':size?'With the offline banner and a draft, can you read the total and click the center of Send? Each height starts from a fresh app.':arrows?'Type a draft and move the caret left. Focus quantity and press Up, then Down. Check the draft and the quoted price.':undo?'Original app recording. Edit the notes, then type “Signal 419” in chat. Undo each in order and redo both. Watch which field changes.':tabs?'Open Tide Pool in two tabs. Add “Pollen 864” to the notes in the first. Type “Signal 419” in chat in the second. Close both tabs and reopen. What survived?':recipe?'Start a chat draft. Add a line to Tide Pool’s notes and save. See whether the job and draft stay together.':'Send “Signal 419” offline, then type “Orchid 792” without sending it. Check what stays in the composer after reconnecting.';
 $('metric1').textContent=phone?'Extra width':(sent||ime)?'Notes':size?'Send center':arrows?'Quantity':(tabs||undo)?'Notes edit':recipe?'What changed':'Chat draft';
 $('metric2').textContent=phone?'Result':(sent||ime)?'Draft':size?'Price text':arrows?'Draft or result':(tabs||undo)?'Chat draft':recipe?'Edits retained':'Sent copies';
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


