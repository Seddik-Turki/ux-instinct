function connectPane(frame,area,source,enter){
 let ready=false;
 const pending=[];
 function send(action,args){
  if(ready)frame.contentWindow.postMessage({paneCommand:action,args},'*');
  else pending.push([action,args])
 }
 const host=e=>{
  if(!frame.isConnected){removeEventListener('message',host);return}
  if(!e.source||e.source!==frame.contentWindow)return;
  const d=e.data||{},k=d.paneEvent;
  if(k==='ready'){
   ready=true;
   send('init',[area.value,area.className,area.placeholder,area.getAttribute('aria-label'),area.spellcheck,area.scrollTop]);
   for(const a of pending)send(...a);
   pending.length=0
  }else if(['compositionstart','compositionend','focus','input','blur','select','keydown','scroll'].includes(k)){
   if(area.value!==d.text)area.value=d.text;
   HTMLTextAreaElement.prototype.setSelectionRange.call(area,d.a,d.b);
   area.scrollTop=d.top;
   if(k==='keydown')area.dispatchEvent(new KeyboardEvent(k,{key:'Enter',repeat:d.repeat,cancelable:true}));
   else if(k!=='select'&&k!=='scroll')area.dispatchEvent(new InputEvent(k,{isComposing:d.ime,inputType:d.type||''}))
  }
 };
 addEventListener('message',host);
 area.focus=(...args)=>send('focus',args);
 area.setSelectionRange=(...args)=>send('setSelectionRange',args);
 function child(enter){
  const a=document.querySelector('textarea');
  const post=(paneEvent,e={})=>parent.postMessage({paneEvent,text:a.value,a:a.selectionStart,b:a.selectionEnd,top:a.scrollTop,ime:e.isComposing,type:e.inputType,repeat:e.repeat},'*');
  addEventListener('message',e=>{
   if(e.source!==parent)return;
   const {paneCommand:k,args:x}=e.data||{};
   if(k==='init'){
    a.value=x[0];a.className=x[1];a.placeholder=x[2];a.setAttribute('aria-label',x[3]);a.spellcheck=x[4];a.scrollTop=x[5]
   }else if(k==='focus'||k==='setSelectionRange')a[k](...x);
   else if(k==='history'&&['undo','redo'].includes(x[0]))document.execCommand(x[0],false,null)
  });
  for(const k of ['compositionstart','compositionend','focus','input','blur','select','keydown','scroll'])a.addEventListener(k,e=>{
   if(k==='keydown'){
    if(!enter||e.key!=='Enter'||e.altKey||e.metaKey||e.ctrlKey||e.shiftKey||e.isComposing||e.keyCode===229)return;
    e.preventDefault()
   }
   post(k,e)
  });
  post('ready')
 }
 frame.srcdoc=source.replace('</html>','<script>('+child.toString()+')('+JSON.stringify(enter)+')<\/script></html>');
 return {get activeElement(){return document.activeElement===frame?area:null},execCommand:cmd=>send('history',[cmd])}
}
