let width512=2, liveIndex=-1;
function draw512(){
 $('first').style.setProperty('--w',([1280,390,320,680][(width512-1)%4])+'px');
 document.querySelectorAll('#width512 button').forEach(b=>b.setAttribute('aria-pressed',String(b.id==='flipState'?width512>4:Number(b.dataset.w)===(width512-1)%4+1)));
 document.querySelectorAll('#first img').forEach((img,i)=>{
   const side=i===sides[index]?1:0;
   img.src='data:image/jpeg;base64,'+records[index].samples[side]['view.'+width512];
   img.parentElement.onclick=()=>{
    $('lookWidth').value='view.'+width512;
    $('look').showModal();switchLook(i);
    $('still').scrollTo(0,0);
    $('still').classList.add('actual');$('pixels').setAttribute('aria-pressed','true');
   }
 });
}
function first512(){
 document.body.classList.add('stills');
 $('openLive').textContent='Try live apps';
 $('exitLook').textContent='Back to designs';
 $('help').textContent=records[index].task;
 document.querySelector('details').open=false;
 draw512();vote()
}
function load(){
 releaseLinks();pending.clear();$('panels').replaceChildren();liveIndex=-1;first512();
}
$('openLive').onclick=()=>{
 if(!document.body.classList.contains('stills')){first512();return}
 document.body.classList.remove('stills');$('openLive').textContent='Back to designs';
 $('exitLook').textContent='Back to live apps';
 if(liveIndex!==index){loadLive();liveIndex=index}
 else layout()
};
$('reset').onclick=loadLive;
document.querySelectorAll('#width512 button').forEach(b=>b.onclick=()=>{width512=b.id==='flipState'?(width512>4?width512-4:width512+4):Number(b.dataset.w)+(width512>4?4:0);draw512()});
$('nextDesign').onclick=()=>{
 for(let n=1;n<=records.length;n++){
  let k=(index+n)%records.length;
  if(!ballots[k].design){index=k;$('trial').value=String(k);load();return}
 }
};
load()
