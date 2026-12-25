const liveLinks=new Map();
function releaseLinks(){
 for(const item of liveLinks.values()){
  clearTimeout(item.timer);
  item.peer.removeEventListener('message',item.receive);
  try{item.peer.close()}catch{}
 }
 liveLinks.clear()
}
function registerPeer(frame,source,label,row){
 const button=document.createElement('button');
 button.type='button';button.textContent='Link tab '+label;
 button.title='Open a second live view of this version with shared practice data';
 row.append(button);
 function deliver(win,data){win?.postMessage(data,'*')}
 button.onclick=()=>{
  const id=frame.contentWindow,old=liveLinks.get(id);
  if(old&&!old.peer.closed){old.peer.focus();return}
  const peer=window.open('about:blank','_blank');
  if(!peer){button.textContent='Allow pop-ups and retry';return}
  peer.opener=null;
  const doc=peer.document;
  doc.title='Linked view '+label;
  doc.body.style.cssText='font:16px system-ui;margin:0;display:grid;place-items:center;height:100dvh';
  doc.body.textContent='Opening linked preview…';
  const other=doc.createElement('iframe');
  other.title='Linked '+label;
  other.setAttribute('sandbox','allow-scripts allow-forms');
  other.setAttribute('allow','fullscreen');
  other.style.cssText='display:block;width:100vw;height:100dvh;border:0';
  function receive(e){
   if(e.source===other.contentWindow&&frame.isConnected&&e.data?.type==='pair-delta')deliver(id,e.data)
  }
  peer.addEventListener('message',receive);
  const item={peer,other,frame,source,receive,queue:[],ready:false};
  liveLinks.set(id,item);
  item.timer=setTimeout(()=>{if(!peer.closed&&!item.started)doc.body.textContent='The app did not respond. Close this tab and try again.'},4500);
  deliver(id,'read-storage-63');
  button.textContent='View linked '+label;
  peer.addEventListener('pagehide',()=>{
   if(liveLinks.get(id)===item)liveLinks.delete(id);
   button.textContent='Link tab '+label
  },{once:true});
 };
}
addEventListener('message',e=>{
 const item=liveLinks.get(e.source);
 if(!item||item.peer.closed||!item.frame.isConnected)return;
 if(e.data?.type==='snapshot-63'&&!item.started&&Array.isArray(e.data.pairs)){
  item.started=true;
  clearTimeout(item.timer);
  item.other.addEventListener('load',()=>{
   item.ready=true;
   for(const d of item.queue)item.other.contentWindow.postMessage(d,'*');
   item.queue=[]
  },{once:true});
  renderFrame(item.other,item.source,e.data.pairs);
  item.peer.document.body.replaceChildren(item.other)
 }
 if(e.data?.type==='pair-delta'){
  if(item.ready)item.other.contentWindow.postMessage(e.data,'*');
  else if(item.started)item.queue.push(e.data)
 }
});
addEventListener('pagehide',releaseLinks);
