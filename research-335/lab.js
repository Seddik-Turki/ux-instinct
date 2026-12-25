let labSide=0;
function showDraft(j,reset=false){
 labSide=j;
 const kind=$('labKind').value, r=records[index], k=Number(j===sides[index]),id='run-'+kind+'-'+j;
 $('labGuide').textContent='Open Lantern. Switch from Birch 416 to Hazel 527, or from Hazel to Birch if Hazel is open. '+(kind==='chat'?'Send that other draft.':'Save without typing. Reopen, switch back and repeat.');
 for(let i=0;i<2;i++)$('lab'+labels[i]).setAttribute('aria-pressed',String(i===j));
 if(reset)$(id)?.remove();
 for(const frame of $('labFrames').children)frame.hidden=frame.id!==id;
 if($(id))return;
 const frame=document.createElement('iframe');
 frame.title='Practice '+labels[j]+' '+kind;
 frame.id=id;
 frame.setAttribute('sandbox','allow-scripts allow-forms');
 $('labFrames').append(frame);
 renderFrame(frame,r.apps[k],r.tests[k][kind]);
}
$('openLab').onclick=()=>{
 $('draftLab').showModal();
 showDraft(mode==='B'?1:0)
};
$('labKind').onchange=()=>showDraft(labSide);
$('labClose').onclick=()=>$('draftLab').close();
$('draftLab').addEventListener('close',()=>{$('labFrames').replaceChildren()});
$('labReset').onclick=()=>showDraft(labSide,true);
for(let j=0;j<2;j++){
 const b=$('lab'+labels[j]);
 b.onclick=()=>showDraft(j);
 b.onkeydown=e=>{
  if(e.defaultPrevented||e.isComposing||e.metaKey||e.altKey||e.shiftKey||e.ctrlKey||!['ArrowLeft','ArrowRight'].includes(e.key))return;
  e.preventDefault();
  const side=e.key==='ArrowRight'?1:0;
  showDraft(side);$('lab'+labels[side]).focus()
 }
}
$('labReopen').onclick=()=>{
 const f=$('run-'+$('labKind').value+'-'+labSide),source=f.contentWindow,button=$('labReopen');
 const stub={f,src:records[index].apps[Number(labSide===sides[index])],button};
 button.disabled=true;
 pending.set(source,stub);
 source.postMessage('read-storage-63','*');
 setTimeout(()=>{
  if(pending.get(source)!==stub)return;
  pending.delete(source);
  button.disabled=false;
  if(f.isConnected)$('labStatus').textContent='Reopen timed out. Your edits are still here. Try again.';
 },2800);
};
$('draftLab').addEventListener('close',()=>{$('labReopen').disabled=false});
