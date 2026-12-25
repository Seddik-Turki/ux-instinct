let step=0;
function drawSequence(){
 const mode=$('method').value;
 const visual=!['switch','touch'].includes(mode);
 const actions=mode==='orbit'?['Select cabinet','Drag background','Right × 4','Left × 4']:visual?['Select cabinet','Right × 4','Left × 4','Up × 4','Down × 4']:mode==='touch'?['Start','Drag','Cancel touch','Drag again','Release','Undo','Redo','Settled']:['Select cabinet','Hold Right','Back view · select workbench','Tap Right','Undo workbench','Undo cabinet','Redo cabinet','Redo workbench'];
 const headings=visual?['Version','Motion','Δ X, Y (px)','Floor X, Z (m)']:['Version','Cabinet','Workbench','Trolley'];
 $('replay').querySelectorAll('th').forEach((el,i)=>el.textContent=headings[i]);
 $('story').textContent=mode==='orbit'?'Drag the background to turn the room. Re-select the cabinet, tap Right and then Left. Watch the cabinet relative to the screen.':visual?'Compare the blue cabinet before and after each set of taps. Right should move it to your right, even when the camera faces the other way.':mode==='touch'?'Cancel a touch drag. Try another drag and then Undo and Redo.':'Hold Right on the cabinet, change camera and move the workbench. Two undos should restore both objects.';
 $('measurement').textContent=visual?'Recorded desktop canvas. Motion estimates use blue pixels. Positive Y means down. Check the images if an object is hidden.':'Position pairs are X and Z in metres. The trolley should stay put.';
 $('move').textContent=(step+1)+' / '+actions.length+' · '+actions[step];
 $('backStep').disabled=step===0;
 $('forwardStep').textContent=step===actions.length-1?'Start over':'Next step';
 const table=$('frames');table.replaceChildren();
 const shots=$('shots');shots.replaceChildren();
 for(let j=0;j<2;j++){
  const side=j===sides[index]?1:0, rows=records[index].samples[side][mode], tr=table.insertRow();
  if(visual){
   const figure=document.createElement('div'),caption=document.createElement('strong'),img=new Image();
   caption.textContent=labels[j];img.alt=labels[j]+' · '+mode+' · '+actions[step];
   img.src=records[index].images[side][mode][step];
   img.style.cssText='display:block;width:100%;height:auto;border-radius:6px;margin-top:4px';
   figure.append(caption,img);shots.append(figure);
  }
  tr.insertCell().textContent=labels[j];
  rows[step].forEach((value,i)=>{let c=tr.insertCell();c.textContent=value||'Empty';if(step&&value!==rows[step-1][i])c.className='changed'})
 }
}
$('replay').addEventListener('keydown',e=>{
 if(e.defaultPrevented||e.altKey||e.ctrlKey||e.metaKey||e.shiftKey||e.isComposing||!['backStep','forwardStep'].includes(e.target.id)||!['ArrowLeft','ArrowRight'].includes(e.key))return;
 e.preventDefault();
 const end=records[index].samples[0][$('method').value].length-1;
 const next=Math.max(0,Math.min(end,step+(e.key==='ArrowRight'?1:-1)));
 if(next===step)return;
 step=next;drawSequence();
 if(!step)$('forwardStep').focus({preventScroll:true});
});
$('method').onchange=()=>{step=0;drawSequence()};
$('backStep').onclick=()=>{step=Math.max(0,step-1);drawSequence()};
$('forwardStep').onclick=()=>{step=(step+1)%records[index].samples[0][$('method').value].length;drawSequence()};
