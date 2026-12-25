function connectField(frame,input,html,chat){
 let ready=false;
 const queue=[];
 function call(method,args){
  if(ready)frame.contentWindow?.postMessage({offprint:method,args},'*');
  else queue.push([method,args])
 }
 input.focus=(...args)=>call('focus',args);
 input.setSelectionRange=(...args)=>call('setSelectionRange',args);
 input.reflow=()=>call('reflow',[]);
 const receive=e=>{
  if(!frame.isConnected){removeEventListener('message',receive);return}
  if(e.source!==frame.contentWindow||!e.data?.fromField)return;
  const d=e.data;
  if(d.kind==='ready'){
   ready=true;
   call('init',[input.value,input.placeholder,input.getAttribute('aria-label')]);
   for(const a of queue)call(...a);
   queue.length=0;
  }else if(d.kind==='height'){
   if(!chat&&d.height>0)frame.style.height=Math.max(220,d.height+12)+'px';
  }else if(d.kind==='caret'){
   if(document.activeElement!==frame)return;
   const view=$('articleScroll'),box=view.getBoundingClientRect(),y=frame.getBoundingClientRect().top+d.top;
   if(y+d.line>box.bottom-8)view.scrollTop+=y+d.line-box.bottom+12;
   else if(y<box.top+4)view.scrollTop-=box.top-y+10;
  }else if(['compositionstart','compositionend','input','blur','keydown','select'].includes(d.kind)){
   if(input.value!==d.value)input.value=d.value;
   HTMLTextAreaElement.prototype.setSelectionRange.call(input,d.start,d.end);
   if(d.kind!=='select')input.dispatchEvent(d.kind==='keydown'?new KeyboardEvent('keydown',{key:'Enter',cancelable:true}):new InputEvent(d.kind,{isComposing:d.composing}))
  }
 };
 addEventListener('message',receive);
 function child(chat){
  const t=document.querySelector('textarea'),post=(kind,o={})=>parent.postMessage({fromField:true,kind,...o},'*');
  function size(){
   if(chat||!t.clientWidth)return;
   t.style.height='1px';
   post('height',{height:t.scrollHeight});
   t.style.height='100%'
  }
  function caret(){
   if(chat||t.selectionStart!==t.selectionEnd)return;
   const mirror=document.createElement('div'),style=getComputedStyle(t),marker=document.createElement('span');
   Object.assign(mirror.style,{position:'absolute',visibility:'hidden',top:'0',left:'0',width:t.clientWidth+'px',font:style.font,lineHeight:style.lineHeight,letterSpacing:style.letterSpacing,whiteSpace:'pre-wrap',overflowWrap:'anywhere'});
   mirror.textContent=t.value.slice(0,t.selectionEnd);
   marker.textContent='\u200b';mirror.append(marker);document.body.append(mirror);
   post('caret',{top:marker.offsetTop,line:parseFloat(style.lineHeight)||30});mirror.remove()
  }
  addEventListener('message',e=>{
   if(e.source!==parent)return;
   const {offprint,args}=e.data||{};
   if(offprint==='init'){
    t.value=args[0];t.placeholder=args[1];t.setAttribute('aria-label',args[2]);size()
   }else if(offprint==='reflow')size();
   else if(['focus','setSelectionRange'].includes(offprint))t[offprint](...args)
  });
  for(const k of ['blur','input','compositionstart','compositionend','keydown','select'])t.addEventListener(k,e=>{
   if(k==='keydown'){
    if(!chat||e.key!=='Enter'||e.shiftKey||e.altKey||e.ctrlKey||e.metaKey||e.isComposing||e.keyCode===229)return;
    e.preventDefault()
   }
   post(k,{value:t.value,start:t.selectionStart,end:t.selectionEnd,composing:e.isComposing});
   if(k==='input'){size();caret()}
  });
  post('ready')
 }
 frame.srcdoc=html.replace('</body>','<script>('+child.toString()+')('+JSON.stringify(chat)+')<\/script></body>')
}
