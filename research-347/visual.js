let lookSide=0;
function switchLook(j){
 lookSide=j;
 const w=$('lookWidth').value;
 $('reading').textContent=records[index].tests[j===sides[index]?1:0][w]||'';
 const img=$('photo');
 const picture=records[index].samples[j===sides[index]?1:0][w];
 if(picture) img.src='data:image/jpeg;base64,'+picture;
 else img.removeAttribute('src');
 img.alt='Version '+labels[j]+' · '+(picture?$('lookWidth').selectedOptions[0].textContent:'Step unavailable');
 for(let k=0;k<2;k++)$('look'+labels[k]).setAttribute('aria-pressed',String(k===j));
}
$('compareSize').onclick=()=>{
 $('look').showModal();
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
