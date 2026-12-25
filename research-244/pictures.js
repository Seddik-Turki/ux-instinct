function showCaptures(){
 const parent=$('bilingual'),group=parent.querySelector('.shots'),popup=parent.querySelector('dialog'),big=popup.querySelector('img');
 group.replaceChildren();
 const close=()=>popup.close();
 popup.querySelector('button').onclick=close;big.onclick=close;
 for(let j=0;j<2;j++){
  const source=records[index].captures[Number(j===sides[index])],side=labels[j];
  const figure=document.createElement('figure'),caption=document.createElement('figcaption');
  caption.textContent='Side '+side;figure.append(caption);
  for(const key of ['draft','sent']){
   if(!source[key])continue;
   const b=document.createElement('button'),img=new Image();
   b.type='button';b.className='shot';
   img.alt='Side '+side+(key==='draft'?' · draft':' · sent message');
   img.src=source[key];
   b.onclick=()=>{big.alt=img.alt;big.src=img.src;popup.showModal()};
   b.append(img);figure.append(b);
  }
  if(source.again||source.single){
   const note=document.createElement('p');
   note.textContent=source.single?'Shift+Enter did not produce a two-line draft.':'The draft was entered again after reopening.';
   figure.append(note);
  }
  group.append(figure);
 }
}
