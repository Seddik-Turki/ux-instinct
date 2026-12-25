function insideField(){
 const x=document.querySelector('textarea');
 const report=(kind,e={})=>parent.postMessage({type:'folklore-field',kind,value:x.value,start:x.selectionStart,end:x.selectionEnd,top:x.scrollTop,composing:!!e.isComposing},'*');
 addEventListener('message',e=>{
  const d=e.data;
  if(e.source!==parent||d?.type!=='folklore-action')return;
  if(d.kind==='init'){x.setAttribute('aria-label',d.label);x.placeholder=d.placeholder;x.value=d.value}
  if(d.kind==='focus')x.focus({preventScroll:true});
  if(d.kind==='selection')x.setSelectionRange(d.start,d.end);
  if(d.kind==='scroll')x.scrollTop=d.top;
  if(['undo','redo'].includes(d.kind)){x.focus({preventScroll:true});document.execCommand(d.kind,false,null);report('input')}
 });
 for(const k of ['compositionstart','compositionend','input','blur','select','scroll','keyup','click'])x.addEventListener(k,e=>report(k,e));
 x.addEventListener('keydown',e=>{
  if(e.isComposing||e.keyCode===229)return;
  if(e.ctrlKey&&!e.metaKey&&e.shiftKey&&!e.altKey&&e.key.toLowerCase()==='z'){
   e.preventDefault();document.execCommand('redo',false,null);report('input')
  }
  if((e.ctrlKey||e.metaKey)&&e.key==='Enter'&&x.dataset.compose==='yes'){
   e.preventDefault();if(!e.repeat)report('send')
  }
 });
 report('ready');
}
const fieldRegistry=new WeakMap();
window.addEventListener('message',e=>{
 const fn=e.source&&fieldRegistry.get(e.source);
 if(fn&&e.data?.type==='folklore-field')fn(e.data);
});
function embeddedField(frame,html,isNotes){
 const x=document.createElement('textarea'),queue=[];
 let ready=false,scroll=0;
 const action=(kind,p={})=>{
  const data={type:'folklore-action',kind,...p};
  if(ready)frame.contentWindow?.postMessage(data,'*');else queue.push(data)
 };
 x.focus=()=>action('focus');
 x.command=cmd=>action(cmd);
 x.setSelectionRange=(start,end)=>action('selection',{start,end});
 Object.defineProperty(x,'scrollTop',{get:()=>scroll,set:top=>action('scroll',{top})});
 fieldRegistry.set(frame.contentWindow,d=>{
  if(!frame.isConnected)return;
  if(d.kind==='ready'){
   ready=true;action('init',{label:frame.title,placeholder:x.placeholder,value:x.value});
   for(const data of queue)frame.contentWindow.postMessage(data,'*');
   return
  }
  x.value=d.value;x.selectionStart=d.start;x.selectionEnd=d.end;scroll=d.top;
  if(d.kind==='send')x.dispatchEvent(new KeyboardEvent('keydown',{ctrlKey:true,key:'Enter'}));
  else if(['compositionstart','compositionend','blur','input'].includes(d.kind))x.dispatchEvent(new InputEvent(d.kind,{isComposing:d.composing}));
 });
 frame.srcdoc=html.replace('<textarea ','<textarea data-compose="'+(isNotes?'no':'yes')+'" ').replace('</body>','<script>('+insideField.toString()+')()<'+'/script></body>');
 return x
}
