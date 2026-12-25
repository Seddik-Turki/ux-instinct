;(()=> {
 // Old visual galleries request version 67. Their embedded editors still speak 63.
 if(!['507','510','511','512','514'].some(n=>location.pathname==='/'+n+'/Review'))return;
 function compatReopen(event){
  const button=event.target.closest?.('button[data-reopen]');
  if(!button)return;
  for(const [source,item] of pending){
   if(item.button===button&&item.f.isConnected&&item.f.contentWindow===source&&item.src.includes('read-storage-63')){
    source.postMessage('read-storage-63','*');
    break;
   }
  }
 }
 document.addEventListener('click',compatReopen);
 window.addEventListener('message',event=>{
  const item=pending.get(event.source);
  if(!item||!item.f.isConnected||item.f.contentWindow!==event.source||event.data?.type!=='snapshot-63')return;
  const pairs=event.data.pairs;
  if(!Array.isArray(pairs)||!pairs.every(t=>Array.isArray(t)&&t.length===2&&t.every(x=>typeof x==='string')))return;
  pending.delete(event.source);
  renderFrame(item.f,item.src,pairs);
  item.button.disabled=false;
 });
})();
