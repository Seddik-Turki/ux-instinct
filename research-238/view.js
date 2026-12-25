function renderShots(){
 $('examples').replaceChildren();$('copynote').textContent='';
 for(let i=0;i<2;i++){
  const box=document.createElement('figure'),caption=document.createElement('figcaption');
  caption.textContent=labels[i]+' · Draft';box.append(caption);
  records[index].shots[Number(i===sides[index])].forEach((src,j)=>{
   if(j){const tag=document.createElement('div');tag.textContent=labels[i]+' · Sent';tag.className='sent';box.append(tag)}
   const pic=new Image();pic.alt=labels[i]+(j?' sent message':' draft')+' with Arabic and English';pic.src=src;box.append(pic);
  });
  $('examples').append(box);
 }
}
$('copytext').onclick=async()=>{
 try{await navigator.clipboard.writeText($('sampletext').value);$('copynote').textContent='Copied'}
 catch{$('sampletext').select();$('copynote').textContent='Sample selected. Press Ctrl+C or ⌘C.'}
};
