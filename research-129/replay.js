let step=0;
function drawSequence(){
 const actions=['Ember · First send','Ember · Send again','Lemon · Send and type draft','Lemon · Reopen','Lemon · Reconnect twice','Ember · Return','Ember · Reopen again','Lemon · Return'];
 $('story').textContent='Each row counts Ready and Again in the current chat. Expect 2 / 0 in Ember and 0 / 1 in Lemon after reconnecting. Pending 702 should stay in Lemon.';
 $('metric1').textContent='Ready / Again';
 $('metric2').textContent='Draft';
 $('move').textContent=(step+1)+' / 8 · '+actions[step];
 $('backStep').disabled=step===0;
 $('forwardStep').textContent=step===7?'Start over':'Next step';
 const table=$('frames');table.replaceChildren();
 for(let j=0;j<2;j++){
  const rows=records[index].samples[j===sides[index]?1:0].rooms,now=rows[step],last=rows[Math.max(0,step-1)];
  const tr=table.insertRow();
  tr.insertCell().textContent=labels[j];
  for(let i=0;i<2;i++){
   const cell=tr.insertCell();
   cell.textContent=now[i]||'Empty';
   if(now[i]!==last[i])cell.className='changed'
  }
 }
}
$('backStep').onclick=()=>{step=Math.max(0,step-1);drawSequence()};
$('forwardStep').onclick=()=>{step=(step+1)%8;drawSequence()};


