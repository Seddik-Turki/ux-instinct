
;(()=>{
 if(!/^\/423\/(Review|Revision)$/.test(location.pathname))return;
 function editor(manual,chat){
  const a=document.querySelector('textarea');
  function state(){return {value:a.value,start:a.selectionStart,end:a.selectionEnd}}
  addEventListener('message',e=>{
   if(e.source!==parent||!e.data?.fieldCommand)return;
   const {fieldCommand:k,args}=e.data;
   if(k==='write')a.value=args[0];
   if(k==='select')a.setSelectionRange(...args);
   if(k==='focus')a.focus({preventScroll:true});
   if(k==='history'){
    document.execCommand(args[0]?'redo':'undo',false,null);
    parent.postMessage({fieldEvent:'complete',...state()},'*');
   }
  });
  for(const k of ['focus','blur','pointerdown','compositionstart','compositionend','keydown','beforeinput','input']){
   a.addEventListener(k,e=>{
    if(!e.isComposing&&e.keyCode!==229){
     if(k==='keydown'){
      const key=e.key.toLowerCase();
      if((e.ctrlKey||e.metaKey)&&!e.altKey&&(manual?['y','z'].includes(key):!chat&&key==='z'))e.preventDefault();
      if(chat&&e.key==='Enter'&&!e.shiftKey&&!e.ctrlKey&&!e.altKey&&!e.metaKey&&!a.value.includes('\n'))e.preventDefault();
     }
     if(manual&&k==='beforeinput'&&['historyUndo','historyRedo'].includes(e.inputType))e.preventDefault();
    }
    const msg={fieldEvent:k,...state()};
    for(const key of ['inputType','isComposing','key','keyCode','ctrlKey','metaKey','altKey','shiftKey','repeat'])msg[key]=e[key];
    parent.postMessage(msg,'*');
   });
  }
 }
 function channel(frame){
  const send=(fieldCommand,...args)=>frame.contentWindow?.postMessage({fieldCommand,args},'*');
  let value='',pending=[];
  const target=new EventTarget();
  Object.defineProperty(target,'value',{get(){return value},set(v){value=v;send('write',v)}});
  target.focus=()=>send('focus');
  target.setSelectionRange=(a,b)=>{target.selectionStart=a;target.selectionEnd=b;send('select',a,b)};
  target.history=redo=>new Promise(resolve=>{
   pending.push(resolve);send('history',redo);
   setTimeout(()=>{const i=pending.indexOf(resolve);if(i!==-1){pending.splice(i,1);resolve()}},1500);
  });
  function receive(e){
   if(e.source!==frame.contentWindow||!e.data?.fieldEvent)return;
   const {fieldEvent:k,start,end,value:v,...attrs}=e.data;
   value=v;target.selectionStart=start;target.selectionEnd=end;
   if(k==='complete'){pending.shift()?.();return}
   if(['focus','blur','pointerdown','compositionstart','compositionend','keydown','beforeinput','input'].includes(k))
    target.dispatchEvent(Object.assign(new Event(k,{cancelable:true}),attrs));
  }
  addEventListener('message',receive);
  const watcher=new MutationObserver(()=>{if(!frame.isConnected){watcher.disconnect();removeEventListener('message',receive)}});
  watcher.observe(frame.parentNode,{childList:true});
  return target;
 }
 function adapt(src){
  if(src.includes('return info.element.contentWindow?.lanternEditor;')){
   return src.replace('window.lanternEditor={',`
    addEventListener('message',e=>{
     if(e.source!==parent)return;
     if(e.data?.fieldSet)window.lanternEditor.set(...e.data.fieldSet);
     if(e.data?.fieldFocus)area.focus();
    });
    for(const k of ['compositionstart','compositionend'])area.addEventListener(k,()=>parent.postMessage({compositionToken:token,on:k==='compositionstart'},'*'));
    window.lanternEditor={`)
    .replace('function editorAPI(info){',`
     addEventListener('message',e=>{
      if(!e.data?.compositionToken)return;
      for(const info of Object.values(frames).flatMap(Object.values))
       if(info.element.contentWindow===e.source)info.preedit=e.data.on;
     });
     function editorAPI(info){`)
    .replace('return info.element.contentWindow?.lanternEditor;',`return {read:()=>({composing:!!info.preedit,sequence:info.seen}),set:(...fieldSet)=>info.element.contentWindow?.postMessage({fieldSet},'*')};`)
    .replaceAll('info.element.contentDocument?.querySelector("textarea")?.focus();',"info.element.contentWindow?.postMessage({fieldFocus:true},'*');");
  }
  const a="const area=f.frame.contentDocument?.querySelector('textarea');";
  const b='const doc=frame.contentDocument,area=doc?.querySelector("textarea");';
  const manual=src.includes(a)&&src.includes('kind:"lantern-ready"');
  if(!manual&&!(src.includes(b)&&src.includes('lanternReady:')))return src;
  const start=manual?'parent.postMessage({kind:"lantern-ready"':'parent.postMessage({lanternReady:';
  const call='('+editor.toString().replaceAll('\\','\\\\')+')('+manual+',$'+'{'+(manual?'isChat':'draft')+'});';
  src=src.replace(start,()=>call+start);
  if(manual)return src.replace(a,()=>'const area=('+channel.toString()+')(f.frame);');
  return src.replace(b,()=>'const area=('+channel.toString()+')(frame);')
    .replace('function nativeHistory(','async function nativeHistory(')
    .replace('doc.execCommand(redo?"redo":"undo",false,null);','await record.area.history(redo);')
    .replace('function writingUndo(','async function writingUndo(')
    .replaceAll('nativeHistory(ed.fields','await nativeHistory(ed.fields');
 }
 window.lanternPreview=adapt;
 const original=renderFrame;
 renderFrame=function(frame,src,pairs){frame.previewSource=src;original(frame,adapt(src),pairs)};
 document.querySelector('small')?.append(' Some embedded editors use a compatibility bridge in the live preview. Replays show the originals.');
})();

