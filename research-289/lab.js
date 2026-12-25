let labSide=0;
function showDraft(j,reset=false){
 labSide=j;
 const kind=$('labKind').value, r=records[index], k=Number(j===sides[index]),id='run-'+kind+'-'+j;
 $('labGuide').textContent='Open Salt Marsh. Two tabs wrote Birch 416 and Hazel 527. '+(kind==='chat'?'Can you find and send Hazel 527?':'Can you find and save the briefing starting with Hazel 527?');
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
