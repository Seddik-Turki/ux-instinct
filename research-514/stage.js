let width514=4, liveIndex=-1;
function draw514(){
 $('first').style.setProperty('--w',([1280,390,320,680][(width514-1)%4])+'px');
 document.querySelectorAll('#width514 button').forEach(b=>b.setAttribute('aria-pressed',String(b.id==='flipState'?width514>4:Number(b.dataset.w)===(width514-1)%4+1)));
 document.querySelectorAll('#first img').forEach((img,i)=>{
   const side=i===sides[index]?1:0;
   img.src='data:image/jpeg;base64,'+records[index].samples[side]['view.'+width514];
   img.parentElement.onclick=()=>{
    $('lookWidth').value='view.'+width514;
    $('look').showModal();switchLook(i);
    $('still').scrollTo(0,0);
    $('still').classList.add('actual');$('pixels').setAttribute('aria-pressed','true');
   }
 });
}
function first514(){
 document.body.classList.add('stills');
 $('openLive').textContent='Try live apps';
 $('exitLook').textContent='Back to designs';
 $('help').textContent=records[index].task;
 document.querySelector('details').open=false;
 draw514();vote()
}
function load(){
 releaseLinks();pending.clear();$('panels').replaceChildren();liveIndex=-1;first514();
}
$('openLive').onclick=()=>{
 if(!document.body.classList.contains('stills')){first514();return}
 document.body.classList.remove('stills');$('openLive').textContent='Back to designs';
 $('exitLook').textContent='Back to live apps';
 if(liveIndex!==index){loadLive();liveIndex=index}
 else layout()
};
$('reset').onclick=loadLive;
document.querySelectorAll('#width514 button').forEach(b=>b.onclick=()=>{width514=b.id==='flipState'?(width514>4?width514-4:width514+4):Number(b.dataset.w)+(width514>4?4:0);draw514()});
$('nextDesign').onclick=()=>{
 for(let n=1;n<=records.length;n++){
  let k=(index+n)%records.length;
  if(!ballots[k].design){index=k;$('trial').value=String(k);load();return}
 }
};
load()

$('land').onclick=()=>{
 const main=document.querySelector('main');
 if(main.classList.contains('compact'))$('phone').click();
 const small=main.classList.toggle('landscape');
 $('land').setAttribute('aria-pressed',String(small));
};
$('phone').addEventListener('click',()=>{
 document.querySelector('main').classList.remove('landscape');
 $('land').setAttribute('aria-pressed','false');
});
