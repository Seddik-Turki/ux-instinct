let step=0;
function drawSequence(){
 const mode=$('method').value;
 const branch=mode.startsWith('drag'), historyMode=branch||mode.startsWith('key');
 const visual=!historyMode&&!['switch','touch'].includes(mode);
 const repeat=mode.startsWith('dragrepeat'), cancel=mode.endsWith('cancel'), released=mode==='dragreleased';
 const late=mode.startsWith('draglate')||mode==='dragreleaseonly';
 const selection=mode==='dragretarget'||mode==='dragfresh',fresh=mode==='dragfresh';
 const actions=selection?['Start',fresh?'Hold then release Right':'Hold Right','Click cabinet',fresh?'Press Right':'Right repeats','Release Right','Tap Right','Settled','Undo','Undo again','Redo','Redo again','Reload']:late?['Start','Hold Right','Drag cabinet',cancel?'Escape and release':'Release mouse',mode==='dragreleaseonly'?'Wait':'Right repeats','Release key','Settled','Undo','Undo again','Redo','Redo again','Reload']:branch?['Start',released?'Hold and release Right':'Hold Right','Drag cabinet',repeat?'Right repeats':'Pause',released?'Wait':'Release Right',cancel?'Press Escape':'Hold pointer','Release pointer','Undo','Undo again','Redo','Redo again','Reload']:historyMode?['Start','Hold Right','Release and return','Tap Right','Undo tap','Undo hold','Redo hold','Redo tap','Reload']:mode==='orbit'?['Select cabinet','Drag background','Right × 4','Left × 4']:visual?['Select cabinet','Right × 4','Left × 4','Up × 4','Down × 4']:mode==='touch'?['Start','Drag','Cancel touch','Drag again','Release','Undo','Redo','Settled']:['Select cabinet','Hold Right','Back view · select workbench','Tap Right','Undo workbench','Undo cabinet','Redo cabinet','Redo workbench'];
 const headings=visual?['Side','Motion','Δ X, Y (px)','Floor X, Z (m)']:['Side','Cabinet','Workbench','Trolley'];
 $('replay').querySelectorAll('th').forEach((el,i)=>el.textContent=headings[i]);
 $('story').textContent=mode==='orbit'?'Drag the background to turn the room. Re-select the cabinet, tap Right and then Left. Watch the cabinet relative to the screen.':visual?'Compare the blue cabinet before and after each set of taps. Right should move it to your right, even when the camera faces the other way.':mode==='touch'?'Cancel a touch drag. Try another drag and then Undo and Redo.':'Hold Right on the cabinet, change camera and move the workbench. Two undos should restore both objects.';
 $('measurement').textContent=visual?'Recorded desktop canvas. Motion estimates use blue pixels. Positive Y means down. Check the images if an object is hidden.':'Position pairs are X and Z in metres. The trolley should stay put.';
 if(historyMode){
  $('story').textContent='Hold Right on the cabinet. '+(mode==='keyblur'?'Switch focus out of the app before releasing the key. Return to the cabinet.':mode==='keyswitch'?'Release the key and select the workbench.':'Release inside the app and select the cabinet again.')+' Tap Right once. Undo twice, redo twice and reload.';
  $('measurement').textContent='X and Z in metres. The first Undo should return to the held position. The second should return to the start. The dots show the cabinet and workbench relative to their starting points, independently of the camera.';
 }
 if(branch){
  $('story').textContent='Hold Right on the workbench for four keydowns. '+(released?'Release Right. ':'Keep holding Right. ')+'Drag the cabinet. '+(repeat?'Let Right repeat once. ':'')+(released?'':'Release Right. ')+(cancel?'Press Escape. ':'')+'Release the mouse, undo twice, redo twice and reload.';
  $('measurement').textContent='Watch the cabinet between steps 3 and 5. A held workbench key should not move the cabinet. '+(cancel?'Escape should cancel only the drag.':'The first Undo should reverse only the drag.')+' X and Z are in metres.';
 }
 if(late){
  $('story').textContent='Hold Right on the workbench. Drag the cabinet, '+(cancel?'press Escape and ':'')+'release the mouse, '+(mode==='dragreleaseonly'?'pause':'allow Right to repeat')+' and release Right. Undo twice and redo twice.';
  $('measurement').textContent='Compare steps 4 and 5. A repeat from the workbench should not nudge the cabinet. The dots show movement relative to the start. X and Z are in metres.';
 }
 if(selection){
  $('story').textContent='Hold Right on the workbench. '+(fresh?'Release it, click the cabinet and press Right.':'Click the cabinet before releasing Right. Let the key repeat.')+' Release Right. Tap it once more. Undo twice, redo twice and reload.';
  $('measurement').textContent=(fresh?'The cabinet should move twice, once for each new press.':'Watch steps 3 to 6. The cabinet should ignore a repeat but move on the next fresh press.')+' The dots show distance from each starting point. X and Z are in metres.';
 }
 $('move').textContent=(step+1)+' / '+actions.length+' · '+actions[step];
 $('backStep').disabled=step===0;
 $('forwardStep').textContent=step===actions.length-1?'Start over':'Next step';
 const table=$('frames');table.replaceChildren();
 const shots=$('shots');shots.replaceChildren();
 for(let j=0;j<2;j++){
  const side=j===sides[index]?1:0, rows=records[index].samples[side][mode], tr=table.insertRow();
  if(historyMode){
   const fig=document.createElement('div');
   const title=document.createElement('strong');title.textContent=labels[j]+' · Movement in metres';fig.append(title);
   const canvas=document.createElement('canvas');canvas.width=640;canvas.height=260;
   canvas.style.cssText='width:100%;display:block;background:#f6f7f9;border-radius:8px';
   const ctx=canvas.getContext('2d');ctx.scale(2,2);
   ctx.font='12px system-ui';ctx.textAlign='center';
   const pos=(t,i)=>rows[t][i].split(', ').map(Number);
   for(let i=0;i<2;i++){
    const x=i*160+80,y=54;
    ctx.strokeStyle='#c8cfd5';ctx.strokeRect(x-68,y-46,136,92);
    ctx.beginPath();ctx.moveTo(x-68,y);ctx.lineTo(x+68,y);ctx.moveTo(x,y-46);ctx.lineTo(x,y+46);ctx.stroke();
    const a=pos(0,i),b=pos(step,i),dx=b[0]-a[0],dz=b[1]-a[1];
    const color=i?'#b63b2c':'#155997';
    ctx.fillStyle=color;ctx.strokeStyle=color;ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(x+dx*25,y-dz*25);ctx.stroke();
    ctx.beginPath();ctx.arc(x+dx*25,y-dz*25,5,0,2*Math.PI);ctx.fill();
    ctx.fillText((i?'Workbench':'Cabinet')+'  '+Math.hypot(dx,dz).toFixed(2)+' m',x,119);
   }
   fig.append(canvas);shots.append(fig);
  }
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
