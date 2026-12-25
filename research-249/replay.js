let step=0;
function drawSequence(){
 const mode=$('method').value,count=8,back=mode.startsWith('back');
 $('story').textContent='Send Signal 419 offline. Open a second tab. Type Pine 826 in the first without sending it. '+(back?'Navigate away in the first tab, reconnect in the second and go Back in the first.':'Reconnect in the second tab and switch back to the first.');
 $('move').textContent=(step+1)+' / 8 · '+['Writer sends offline','Second tab opens','Writer types a draft','Second tab reconnects',back?'Writer returns via Back':'Writer regains focus','Writer closed · second tab','Both closed · reopen','Switch project'][step];
 $('explain').textContent='Gold marks changes between observations, including tab switches. In chat means one visible copy without a queue label. Use ← and → on the replay buttons.';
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
