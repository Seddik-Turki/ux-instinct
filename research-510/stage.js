let width510=2, liveIndex=-1;
function draw510(){
 $('first').style.setProperty('--w',(width510===3?680:390)+'px');
 document.querySelectorAll('#width510 button').forEach(b=>b.setAttribute('aria-pressed',String(Number(b.dataset.w)===width510)));
 document.querySelectorAll('#first img').forEach((img,i)=>{
   const side=i===sides[index]?1:0;
   img.src='data:image/jpeg;base64,'+records[index].samples[side]['view.'+width510];
   img.parentElement.onclick=()=>{
    $('lookWidth').value='view.'+width510;
    $('look').showModal();switchLook(i);
    $('still').scrollTo(0,0);
    $('still').classList.add('actual');$('pixels').setAttribute('aria-pressed','true');
   }
 });
}
function first510(){
 document.body.classList.add('stills');
 $('openLive').textContent='Try live apps';
 $('exitLook').textContent='Back to designs';
 $('help').textContent=records[index].task;
 document.querySelector('details').open=false;
 draw510();vote()
}
function load(){
 releaseLinks();pending.clear();$('panels').replaceChildren();liveIndex=-1;first510();
}
$('openLive').onclick=()=>{
 if(!document.body.classList.contains('stills')){first510();return}
 document.body.classList.remove('stills');$('openLive').textContent='Back to designs';
 $('exitLook').textContent='Back to live apps';
 if(liveIndex!==index){loadLive();liveIndex=index}
 else layout()
};
$('reset').onclick=loadLive;
document.querySelectorAll('#width510 button').forEach(b=>b.onclick=()=>{width510=Number(b.dataset.w);draw510()});
$('nextDesign').onclick=()=>{
 for(let n=1;n<=records.length;n++){
  let k=(index+n)%records.length;
  if(!ballots[k].design){index=k;$('trial').value=String(k);load();return}
 }
};
load()
