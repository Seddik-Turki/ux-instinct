let width507=innerWidth<740?390:1280, liveIndex=-1;
function draw507(){
 $('first').style.setProperty('--w',width507+'px');
 document.querySelectorAll('#width507 button').forEach(b=>b.setAttribute('aria-pressed',String(Number(b.dataset.w)===width507)));
 document.querySelectorAll('#first img').forEach((img,i)=>{
   const side=i===sides[index]?1:0;
   img.src='data:image/jpeg;base64,'+records[index].samples[side]['view.'+width507];
   img.parentElement.onclick=()=>{
    $('lookWidth').value='view.'+width507;
    $('look').showModal();switchLook(i);
    $('still').scrollTo(0,0);
    $('still').classList.add('actual');$('pixels').setAttribute('aria-pressed','true');
   }
 });
}
function first507(){
 document.body.classList.add('stills');
 $('openLive').textContent='Try live apps';
 $('exitLook').textContent='Back to designs';
 $('help').textContent=records[index].task;
 document.querySelector('details').open=false;
 draw507();vote()
}
function load(){
 releaseLinks();pending.clear();$('panels').replaceChildren();liveIndex=-1;first507();
}
$('openLive').onclick=()=>{
 if(!document.body.classList.contains('stills')){first507();return}
 document.body.classList.remove('stills');$('openLive').textContent='Back to designs';
 $('exitLook').textContent='Back to live apps';
 if(liveIndex!==index){loadLive();liveIndex=index}
 else layout()
};
$('reset').onclick=loadLive;
document.querySelectorAll('#width507 button').forEach(b=>b.onclick=()=>{width507=Number(b.dataset.w);draw507()});
$('nextDesign').onclick=()=>{
 for(let n=1;n<=records.length;n++){
  let k=(index+n)%records.length;
  if(!ballots[k].design){index=k;$('trial').value=String(k);load();return}
 }
};
load()
