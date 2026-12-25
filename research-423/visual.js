let lookSide=0;
const sections=Array.from($('lookWidth').querySelectorAll('optgroup'));
sections.forEach((group,i)=>$('testGroup').add(new Option(group.label,String(i))));
$('testGroup').onchange=()=>{
 const group=sections[$('testGroup').selectedIndex];
 $('lookWidth').value=group.firstElementChild.value;
 $('lookWidth').onchange();
};
function switchLook(j){
 lookSide=j;
 const w=$('lookWidth').value;
 const active=$('lookWidth').selectedOptions[0].parentElement;
 $('testGroup').selectedIndex=sections.indexOf(active);
 sections.forEach(g=>g.hidden=g!==active);
 $('reading').textContent=records[index].tests[j===sides[index]?1:0][w]||'';
 $('earlier').disabled=$('lookWidth').selectedIndex===0;
 $('later').disabled=$('lookWidth').selectedIndex===$('lookWidth').options.length-1;
 const img=$('photo');
 const picture=records[index].samples[j===sides[index]?1:0][w];
 img.hidden=!picture;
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
function moveStep(distance){
 const sel=$('lookWidth'),idx=sel.selectedIndex+distance;
 if(idx<0||idx>=sel.options.length)return;
 sel.selectedIndex=idx;sel.onchange();
 if(document.activeElement===document.body)$('look'+labels[lookSide]).focus({preventScroll:true})
}
$('earlier').onclick=()=>moveStep(-1);
$('later').onclick=()=>moveStep(1);
$('look').addEventListener('keydown',e=>{
 if(e.target.tagName==='SELECT'||e.altKey||e.metaKey||e.ctrlKey||e.isComposing)return;
 if(['ArrowUp','ArrowDown'].includes(e.key)&&!e.target.closest('#still')){
  e.stopPropagation();e.preventDefault();moveStep(e.key==='ArrowUp'?-1:1);return
 }
 if(['ArrowLeft','ArrowRight'].includes(e.key)){
  e.stopPropagation();e.preventDefault();switchLook(e.key==='ArrowLeft'?0:1);
  if(e.target===$('lookA')||e.target===$('lookB'))$('look'+labels[lookSide]).focus({preventScroll:true})
 }
});
