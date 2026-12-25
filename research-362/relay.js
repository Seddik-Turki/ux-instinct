;(()=>{
 // The child checks event.source against its own parent. Post from the linked
 // document's realm, keeping the opener disconnected and sandbox unchanged.
 if(typeof liveLinks==='undefined'||!(liveLinks instanceof Map))return;
 window.addEventListener('message',event=>{
  if(event.data?.type!=='pair-delta')return;
  const item=liveLinks.get(event.source);
  if(!item?.started||item.peer.closed||!item.frame.isConnected)return;
  const send=()=>{
   if(item.peer.closed||!item.other.isConnected||liveLinks.get(event.source)!==item)return;
   const doc=item.peer.document;
   if(!item.peer.sendLocalPreview){
    const script=doc.createElement('script');
    script.textContent="window.sendLocalPreview=(child,delta)=>child.postMessage(delta,'*')";
    doc.head.appendChild(script);
    script.remove();
   }
   item.peer.sendLocalPreview(item.other.contentWindow,event.data);
  };
  if(item.ready)send();
  else item.other.addEventListener('load',send,{once:true});
 },true);
})();
