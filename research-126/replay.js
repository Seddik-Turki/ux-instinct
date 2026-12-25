let step=0;
function drawSequence(){
 const recipe=$('method').value==='recipe';
 const tabs=$('method').value==='tabs';
 const undo=['keyboard','native'].includes($('method').value);
 const arrows=$('method').value==='arrows';
 const actions=arrows?['Chat · Left','Yield · Up','Yield · Down','Ingredient check']:undo?['Undo method','Undo chat','Redo method','Redo chat']:tabs?['Tab 2 · Before editing','Tab 1 · Save method','Tab 2 · Type draft','Fresh tab · Reopen']:recipe?['Save method','Increase yield','Switch recipes and return','Close and reopen']:['Send offline','Type another draft','Reconnect twice','Close and reopen'];
 $('story').textContent=arrows?'Type a draft and move the caret left. Focus yield and press Up, then Down. Check the draft and ingredient amounts.':undo?'Original app recording. Edit the method, then type “Signal 419” in chat. Undo each in order and redo both. Watch which field changes.':tabs?'Open Ember Loaf in two tabs. Add “Pollen 864” to the method in the first. Type “Signal 419” in chat in the second. Close both tabs and reopen. What survived?':recipe?'Start a chat draft. Add a line to Ember Loaf’s method and save. See whether the recipe and draft stay together.':'Send “Signal 419” offline, then type “Orchid 792” without sending it. Check what stays in the composer after reconnecting.';
 $('metric1').textContent=arrows?'Yield':(tabs||undo)?'Method edit':recipe?'What changed':'Chat draft';
 $('metric2').textContent=arrows?'Draft or result':(tabs||undo)?'Chat draft':recipe?'Edits retained':'Sent copies';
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


