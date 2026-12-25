let lookSide=0;
function switchLook(j){
 lookSide=j;updateTarget();
 const w=$('lookWidth').value;
 const img=$('photo');
 img.src='data:image/jpeg;base64,'+records[index].samples[j===sides[index]?1:0][w];
 img.alt='Version '+labels[j]+' at '+w+' pixels';
 for(let k=0;k<2;k++)$('look'+labels[k]).setAttribute('aria-pressed',String(k===j));
}
$('compareSize').onclick=()=>{
 $('aim').setAttribute('aria-pressed','false');$('look').showModal();
 switchLook(mode==='B'?1:0);
 $('still').scrollTo(0,0);
};
$('exitLook').onclick=()=>$('look').close();
$('pixels').onclick=()=>$('pixels').setAttribute('aria-pressed',String($('still').classList.toggle('actual')));
$('lookWidth').onchange=()=>{switchLook(lookSide);$('still').scrollTo(0,0)};
$('lookA').onclick=()=>switchLook(0);
$('lookB').onclick=()=>switchLook(1);
$('look').addEventListener('keydown',e=>{
 if(e.target.tagName==='SELECT'||e.altKey||e.metaKey||e.ctrlKey||e.isComposing)return;
 if(['ArrowLeft','ArrowRight'].includes(e.key)){
  e.stopPropagation();e.preventDefault();switchLook(e.key==='ArrowLeft'?0:1);
  if(e.target===$('lookA')||e.target===$('lookB'))$('look'+labels[lookSide]).focus({preventScroll:true})
 }
});
function updateTarget(){
 const w=Number($('lookWidth').value);
 const d=records[index].metrics[Number(lookSide===sides[index])][w];
 const enabled=$('aim').getAttribute('aria-pressed')==='true';
 $('aim').textContent=enabled?'Hide target':'Show target';
 const mark=$('pin'),result=$('readout');
 result.hidden=!enabled;
 const inView=d.center&&d.center[0]>=0&&d.center[0]<w&&d.center[1]>=0&&d.center[1]<d.height;
 mark.hidden=!enabled||!inView;
 if(inView){
  mark.style.left=100*(d.center[0]+0.5)/w+'%';
  mark.style.top=100*(d.center[1]+0.5)/d.height+'%';
 }
 if(!enabled)return;
 result.dataset.hit=String(Boolean(d.moved));
 const outcome=!d.total?'No blue target detected.':!inView?'The target center is outside the view.':!d.center[2]?'A control covers the target center.':d.moved?'Clicking the center and pressing → moved only the pedestal.':'Clicking the center and pressing → failed to move just the pedestal.';
 result.textContent=outcome+(d.total?' The canvas receives clicks on '+Math.round(d.open/d.total*100)+'% of the blue area. The largest clear square measures '+d.best+' × '+d.best+' px.':'');
}
$('aim').onclick=()=>{
 $('aim').setAttribute('aria-pressed',String($('aim').getAttribute('aria-pressed')!=='true'));
 updateTarget();
};
