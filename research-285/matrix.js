function renderMatrix(){
 const idx=Number($('editFirst').value)*2+Number($('closeFirst').value);
 for(const id of ['after','typeAfter']){
  const table=$(id);table.replaceChildren();
  for(let j=0;j<2;j++){
   const row=table.insertRow(),entry=records[index].tests[Number(j===sides[index])];
   row.insertCell().textContent=labels[j];
   const data=id==='after'?entry.recovery[idx]:entry.typing;
   data.forEach((v,i)=>{
    const c=row.insertCell();
    if(id==='after'&&i===1){c.textContent=v;if(v!==1)c.className='lost'}
    else{c.textContent=id==='after'?(v?'Kept':'Lost'):(v?'Yes':'No');if(!v)c.className='lost'}
   });
  }
 }
}
$('editFirst').onchange=$('closeFirst').onchange=renderMatrix;
