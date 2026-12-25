function editDocument(el,changed){
 const frame=document.createElement('iframe'),note=el.id.startsWith('notes-');
 frame.dataset.kind=note?'note':'msg';
 frame.title=el.getAttribute('aria-label')||el.labels?.[0]?.textContent||'Rehearsal notes';
 frame.className=el.className;
 if(!frame.className)frame.className='castField';
 frame.style.cssText='display:block;width:100%;padding:0;border:0;resize:vertical;overflow:auto;max-width:100%;';
 if(el.className==='body')frame.style.height='var(--notes-height,335px)';
 if(!el.className)frame.style.height='69px';
 const init={type:'init',label:frame.title,placeholder:el.placeholder,value:el.value,cls:el.className,css:document.querySelector('style').textContent,note};
 let pre=false,ready=false,focus=false;
 function post(type,value){frame.contentWindow?.postMessage({type,value},'*')}
 const control={isComposing:()=>pre,composing:()=>pre,breakGroup(){},replace(v){el.value=v;changed(v);post('replace',v)}};
 if(typeof controllers!=='undefined')controllers.set(el,control);
 el.focus=()=>{if(ready)post('focus');else focus=true};
 function inner(){
  const t=document.querySelector('textarea');
  let pre=false,initial=false;
  const tell=(type,value)=>parent.postMessage({field96:true,type,value},'*');
  addEventListener('message',e=>{
   if(e.source!==parent)return;
   const m=e.data;
   if(m.type==='init'&&!initial){
    initial=true;
    const css=document.createElement('style');
    css.textContent=m.css+' html,body,body.compose{padding:0!important;border:0!important;background:transparent!important;width:100%;height:100%;margin:0;overflow:hidden}textarea,textarea.body,textarea.notes,textarea.composer,.compose textarea{width:100%;height:100%;min-height:0;margin:0;resize:none;outline-offset:-3px}textarea:focus-visible{outline:2px solid #6473a4!important;outline-offset:-2px!important}';
    document.head.append(css);
    t.setAttribute('aria-label',m.label);t.placeholder=m.placeholder;t.className=m.cls;
    t.value=m.value;if(!m.cls)t.parentElement.className='compose';
    tell('ready')
   }else if(m.type==='focus')t.focus();
   else if(m.type==='replace'){t.focus();t.select();if(!document.execCommand('insertText',false,m.value))t.value=m.value}
  });
  t.addEventListener('compositionstart',()=>{pre=true;tell('pre')});
  t.addEventListener('compositionend',()=>{pre=false;queueMicrotask(()=>tell('edit',t.value))});
  t.addEventListener('input',e=>{if(!pre&&!e.isComposing)tell('edit',t.value)});
  t.addEventListener('blur',()=>{if(!pre)tell('blur')});
  t.addEventListener('keydown',e=>{if(e.key==='Enter'&&(e.ctrlKey||e.metaKey)&&!e.isComposing&&!pre&&t.className==='composer'){e.preventDefault();tell('send')}});
  tell('load')
 }
 const onmsg=e=>{
  if(!frame.isConnected||e.source!==frame.contentWindow||!e.data?.field96)return;
  const {type,value}=e.data;
  if(type==='load')frame.contentWindow.postMessage(init,'*');
  if(type==='ready'){ready=true;if(focus)post('focus')}
  if(type==='pre')pre=true;
  if(type==='edit'){pre=false;if(el.value!==value){el.value=value;changed(value)}}
  if(type==='blur')el.dispatchEvent(new Event('blur'));
  if(type==='send')el.dispatchEvent(new KeyboardEvent('keydown',{key:'Enter',ctrlKey:true}));
 };
 window.addEventListener('message',onmsg);
 frame.srcdoc='<!doctype html><meta charset="utf-8"><body><textarea></textarea><script>('+inner.toString()+')()<'+ '/script>';
 if(el.labels?.length)for(const label of el.labels)label.onclick=()=>el.focus();
 el.replaceWith(frame);
 const watch=new MutationObserver(()=>{if(!frame.isConnected){window.removeEventListener('message',onmsg);watch.disconnect()}});
 watch.observe(frame.parentElement,{childList:true});
 return control;
}

