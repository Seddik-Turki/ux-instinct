let step=0;
function drawSequence(){
 const recipe=$('method').value==='recipe';
 const tabs=$('method').value==='tabs';
 const undo=['keyboard','native'].includes($('method').value);
 const arrows=$('method').value==='arrows';
 const size=$('method').value==='size';
 const mode=$('method').value,ime=mode==='ime',phone=mode==='phone',round=mode.startsWith('round'),sent=round||mode.startsWith('sent');
 const interrupted=mode==='interrupt';
 const actions=mode==='rapid'?['Type Dahlia 386','Focus after typing','Chat draft','First message']:mode==='continuity'?['Focus after click','Type Iris 174','After reconnect','Copies of first message']:mode==='stale'?(['Open second tab','Edit second draft','Close second tab','Switch first and reopen']):mode==='chatundo'?['New draft','Undo','Undo again','Redo']:mode==='sequential'?['Undo and redo','Save care','Increase by one','Reopen']:interrupted?['Fern before close','Fern reopened','Basil after reconnect','Fern after reconnect']:ime?['Preedit privacy','Commit 港','Local storage','Reload']:phone?['390 px wide','360 px wide','320 px wide','Summary']:round?['Type new draft','Undo once','Redo','Undo care instructions']:sent?['Undo new draft','Undo again','Redo new draft','Undo care instructions']:size?['1280 × 860','1280 × 720','1280 × 600','Heights passed']:arrows?['Chat · Left','Quantity · Up','Quantity · Down','Price check']:undo?['Undo care instructions','Undo chat','Redo care instructions','Redo chat']:tabs?['Tab 2 · Before editing','Tab 1 · Save care instructions','Tab 2 · Type draft','Fresh tab · Reopen']:recipe?['Save care instructions','Increase quantity','Switch batches and return','Close and reopen']:['Send offline','Type another draft','Reconnect twice','Close and reopen'];
 $('story').textContent=mode==='rapid'?'Click Send, then start typing immediately in chat or click the care editor first and type there. Both tests use the same words. Check the destination and the number of messages.':mode==='continuity'?'Click Send on Signal 419. Wait 400 ms and type Iris 174 without clicking again. The first message should arrive once and the second should stay in the composer. The offline run reconnects after typing.':mode==='stale'?('Start Cuttings 305 in Basil. Open another tab and replace the draft with Seedlings 743. Close the second tab. Switch the first to Fern and close it. The last row shows Fern before closing and Basil after reopening.'):mode==='chatundo'?'Send Signal 419. Insert Iris 174 as one edit, undo twice and redo once. The new draft should return. Look for old text in the composer.':mode==='sequential'?'Leave a draft in chat. Edit care, undo and redo, then save. Increase quantity by one. Reopen and check the care instructions, draft, new quantity and updated price.':interrupted?'Send Ready 846 twice in Basil and Again 325 once in Fern while offline. Leave Pending 702 unsent in Fern. Reopen, reconnect twice and reopen again. Counts show Ready / Again in the visible conversation.':ime?'Compose みなと, confirm 港 and reload. Only the confirmed character should be saved. Care and chat are tested separately.':phone?'Measure the horizontal page overflow at each phone width. A one-pixel tolerance covers rounding.':round?'After sending, type Iris 174 one character at a time. Undo once, then redo. Undoing care instructions should leave Iris 174 intact.':sent?'Edit care instructions. Send “Signal 419” and type “Iris 174”. Undo chat twice, redo once and undo care instructions. The sent message should stay out of the composer.':size?'With the offline banner and a draft, can you read the total and click the center of Send? Each height starts from a fresh app.':arrows?'Type a draft and move the caret left. Focus quantity and press Up, then Down. Check the draft and the quoted price.':undo?'Original app recording. Edit the care instructions, then type “Signal 419” in chat. Undo each in order and redo both. Watch which field changes.':tabs?'Open Velvet Basil in two tabs. Add “Pollen 864” to the care instructions in the first. Type “Signal 419” in chat in the second. Close both tabs and reopen. What survived?':recipe?'Start a chat draft. Add a line to Velvet Basil’s care instructions and save. See whether the batch and draft stay together.':'Send “Signal 419” offline, then type “Orchid 792” without sending it. Check what stays in the composer after reconnecting.';
 $('metric1').textContent=mode==='rapid'?'Chat':mode==='continuity'?'Online':mode==='stale'?(step===3?'Fern':'First tab'):mode==='chatundo'?'Shortcut':mode==='sequential'?'Action':interrupted?'Ready / Again':phone?'Extra width':(sent||ime)?'Care':size?'Send center':arrows?'Quantity':(tabs||undo)?'Care edit':recipe?'What changed':'Chat draft';
 $('metric2').textContent=mode==='rapid'?'Care':mode==='continuity'?'Offline':mode==='stale'?(step===3?'Basil':'Second tab'):mode==='chatundo'?'Browser':mode==='sequential'?'Kept':interrupted?'Draft':phone?'Result':(sent||ime)?'Draft':size?'Price text':arrows?'Draft or result':(tabs||undo)?'Chat draft':recipe?'Edits retained':'Sent copies';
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


