let step=0;
function drawSequence(){
 const box=$('shots');box.replaceChildren()
 for(let j=0;j<2;j++){
  const v=records[index].samples[j===sides[index]?1:0][$('method').value]
  $('story').textContent=v.title
  const el=document.createElement('div'),img=new Image(),title=document.createElement('p'),btn=document.createElement('button')
  title.textContent=labels[j]+' · '+(v.extra>1?v.extra+' px overflow':'Fits width')
  img.style.cssText='width:100%;max-width:320px;display:block'
  img.src='data:image/jpeg;base64,'+v.image
  img.alt=labels[j]+' at '+($('method').value.endsWith('Wide')?'900':'320')+' pixels'
  btn.style.cssText='width:100%;display:block;padding:0;cursor:zoom-in;height:auto'
  btn.setAttribute('aria-label','Enlarge '+img.alt)
  btn.onclick=()=>{const view=$('large').querySelector('img');view.src=img.src;view.alt=img.alt;$('large').showModal()}
  btn.append(img);el.append(title,btn);box.append(el)
 }
}
$('method').onchange=drawSequence;
