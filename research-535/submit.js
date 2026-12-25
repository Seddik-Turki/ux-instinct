;(()=>{
 const by=id=>document.getElementById(id), backup=by('export');
 const css=document.createElement('style');
 css.textContent='#submitVote{font-weight:600;background:#155a48;color:#fff;border-color:#155a48;padding:10px 20px;min-width:130px}#submitVote:disabled{opacity:1;background:#dee5e0;border-color:#d2dcd6;color:#445d51;cursor:default}#submitInfo{font-size:13px;color:#39554c;max-width:340px}#submitInfo.error{color:#9f361d}#voteBar{display:flex;align-items:center;gap:12px;flex-wrap:wrap;margin-left:auto}#hubLink{font-size:14px;color:#155a48}#export{font-size:13px;margin-left:10px}#saved{display:none}@media(max-width:900px){#voteBar{grid-column:1/-1;width:100%;justify-content:space-between;margin-top:6px}#submitInfo{flex:1;min-width:125px}}';
 document.head.append(css);
 const bar=document.createElement('div');
 bar.id='voteBar';
 bar.innerHTML='<span id="submitInfo" role="status" aria-live="polite"></span><button type="button" id="submitVote">Submit votes</button>';
 document.querySelector('aside').append(bar);
 const link=document.createElement('a');
 link.id='hubLink';link.href='/';link.textContent='All reviews';
 backup.replaceWith(link);
 by('clear').after(backup);
 backup.textContent='Export CSV backup';
 const button=by('submitVote'),info=by('submitInfo');
 const digest='__DIGEST__',key=ballotKey+':submit:'+location.pathname+':'+digest;
 let state,writing=false,notice='',failed=false;
 try{state=JSON.parse(localStorage.getItem(key))}catch{}
 if(!state)state={ballot:crypto.randomUUID().replaceAll('-',''),revision:0,last:''};
 const persist=()=>{try{localStorage.setItem(key,JSON.stringify(state))}catch{}};
 persist();
 const rows=()=>ballots.map((v,i)=>({side:sides[i]?'B':'A',design:v.design||null,behavior:v.behavior||null,designSeen:!!v.designSeen,behaviorSeen:!!v.behaviorSeen,seen:!!v.seen}));
 const signature=list=>JSON.stringify(list.map(({seen,...r})=>r));
 function refresh(){
  const data=rows(),count=data.filter(r=>r.design||r.behavior).length,done=signature(data)===state.last;
  button.disabled=writing||!count||done;
  button.textContent=writing?'Submitting…':done?'Submitted ✓':failed?'Retry submit':state.revision?'Update votes':'Submit votes';
  info.classList.toggle('error',failed);
  const progress=count+' of '+data.length+' pairs';
  info.textContent=writing?'Saving to this computer…':failed?notice:done?'Saved to workspace · '+progress:!count?'Choose A, B or Tie to submit.':(state.revision?'Unsaved changes':'Ready to submit')+' · '+progress;
  if(typeof captureTasks!=='undefined' && captureTasks && !writing && !failed && count){
   const first=ballots.filter(firstComplete).length;
   const second=ballots.filter(secondComplete).length;
   const total=ballots.length;
   const phase=first===total;
   const v=ballots[index];
   const pair='Pair '+(index+1);
   const status=done?'Votes saved':state.revision?'Unsaved changes':'Ready to submit';
   const progress=phase?'With instructions '+second+'/'+total:'First pass '+first+'/'+total;
   let next='';
   if(second===total)next=done?'All pairs complete.':'Submit to save the final answers.';
   else if(!v.design)next=pair+' needs a design vote.';
   else if(phase?secondComplete(v):firstComplete(v)){
    const target=ballots.findIndex(b=>!(phase?secondComplete(b):firstComplete(b)));
    next='Continue with pair '+(target+1)+'.';
   }else if(document.body.classList.contains('stills'))next='Choose “Try live apps” to continue pair '+(index+1)+'.';
   else if(phase&&!v.hint)next='Show instructions for this pair.';
   else{
    const missing=['A','B'].filter(side=>!v[(phase?'prompted':'first')+side]);
    next=missing.length?'Mark '+missing.join(' and ')+' as Done, Stuck or Skip.':'Choose an interaction vote.';
   }
   info.textContent=status+' · '+progress+' · '+next;
  }
 }
 async function submitVotes(){
  if(button.disabled)return;
  const data=rows();
  writing=true;failed=false;refresh();
  const timer=new AbortController(),timeout=setTimeout(()=>timer.abort(),9000);
  try{
   const response=await fetch('/submit'+location.pathname,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({ballot:state.ballot,revision:state.revision,digest,rows:data}),signal:timer.signal});
   if(response.status===409){failed=true;notice='Another tab saved changes. Reload before submitting.';return}
   if(!response.ok)throw Error();
   const result=await response.json();
   if(!result.submitted||!result.revision)throw Error();
   state.last=signature(data);state.revision=result.revision;persist();
  }catch{
   failed=true;notice='Not confirmed. Open Start reviews.cmd and retry here.';
  }finally{clearTimeout(timeout);writing=false;refresh()}
 }
 if(typeof captureTasks!=='undefined' && captureTasks){
  const observer=new MutationObserver(refresh);
  observer.observe(document.body,{attributes:true,attributeFilter:['class']});
 }
 button.onclick=submitVotes;
 const originalVote=vote;
 vote=function(){originalVote();refresh()};
 by('clear').onclick=()=>{
  if(writing||!confirm('Start a new ballot? Previous submissions will stay saved. Unsubmitted changes will be lost.'))return;
  try{localStorage.removeItem(ballotKey);localStorage.removeItem(key)}catch{}
  location.reload()
 };
 window.addEventListener('keydown',e=>{
  if(e.key==='Enter'&&(e.ctrlKey||e.metaKey)&&!e.isComposing&&!e.repeat){e.preventDefault();submitVotes()}
 });
 button.title='Submit all rated pairs · Ctrl+Enter';
 refresh();
})();


;(()=>{
 const panels=document.getElementById('panels');
 const standalonePages=new Map();
 if(!panels||panels.dataset.screenTools)return;
 panels.dataset.screenTools='ready';
 const style=document.createElement('style');
 style.textContent=`
 #look #photo[hidden]{display:none} #panels .screenActions{display:inline-flex;gap:4px;align-items:stretch}
 #panels .screenActions button{display:inline-flex;align-items:center;justify-content:center;gap:6px;padding:8px 10px;min-height:38px}
 #panels .screenActions .goFull{background:#232c2b;color:white;border-color:#232c2b}
 #panels .screenActions .goFull:hover{background:#394945}
 #panels .screenActions button.openAlone:last-child::after{content:none}
 #panels .screenActions{flex-wrap:wrap;max-width:100%}
 #panels .screenActions button{white-space:nowrap}
 #panels .screenActions button:focus-visible{outline-offset:2px}
 #panels iframe:fullscreen{position:fixed!important;inset:0!important;width:100vw!important;height:100vh!important;min-width:0!important;min-height:0!important;max-width:none!important;max-height:none!important;border:0!important;border-radius:0!important;margin:0!important;transform:none!important;background:white!important}
 #panels iframe:fullscreen::backdrop{background:white}
 #panels .screenNote{font-size:13px;color:#7d3028;flex-basis:100%}
 `;
 document.head.append(style);
 let returnTo=null;
 document.addEventListener('fullscreenchange',()=>{
  if(!document.fullscreenElement&&returnTo){
   const button=returnTo;returnTo=null;
   if(button.isConnected)button.focus({preventScroll:true});
  }
 });
 const icon=d=>'<svg width="16" height="16" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="'+d+'"/></svg>';
 function attach(){
  Array.from(panels.children).slice(0,2).forEach((section,i)=>{
   const row=section.querySelector('.row'),frame=section.querySelector('iframe');
   if(!row||!frame||row.querySelector('.screenActions'))return;
   const label='AB'[i],group=document.createElement('span');
   group.className='screenActions';
   const full=document.createElement('button'),tab=document.createElement('button');
   full.type=tab.type='button';
   full.className='goFull';
   full.innerHTML=icon('M8 3H3v5m13-5h5v5M3 16v5h5m13-5v5h-5')+'Full screen '+label;
   full.title='Show only version '+label+' · Esc to return';
   tab.innerHTML=icon('M14 3h7v7m0-7L10 14M10 5H4a1 1 0 0 0-1 1v14a1 1 0 0 0 1 1h14a1 1 0 0 0 1-1v-6');
   tab.className='openAlone';
   tab.append('New tab');
   tab.setAttribute('aria-label','Open '+label+' in a new tab');
   tab.title='Open '+label+' in a new tab from its starting state';
   function explain(message){
    let note=row.querySelector('.screenNote');
    if(!note){note=document.createElement('span');note.className='screenNote';note.setAttribute('role','status');row.append(note)}
    note.textContent=message;
   }
   full.onclick=async()=>{
    try{
     if(!frame.requestFullscreen||!document.fullscreenEnabled)throw Error();
     returnTo=full;
     await frame.requestFullscreen({navigationUI:'hide'});
     if(document.fullscreenElement===frame)frame.focus({preventScroll:true});
     row.querySelector('.screenNote')?.remove();
    }catch{
     returnTo=null;
     explain('Full screen is unavailable here. Use New tab beside Full screen '+label+' to open a new tab.');
    }
   };
   tab.onclick=()=>{
    if(!frame.srcdoc){explain('Wait for the preview to load, then try again.');return}
    const page=document.implementation.createHTMLDocument('Version '+label);
    const viewport=page.createElement('meta');
    viewport.name='viewport';viewport.content='width=device-width, initial-scale=1';
    page.head.append(viewport);
    page.body.style.cssText='margin:0;overflow:hidden;background:white';
    const app=page.createElement('iframe');
    app.title='Version '+label;
    app.setAttribute('sandbox',frame.getAttribute('sandbox')||'');
    app.setAttribute('allow','fullscreen');
    app.style.cssText='position:fixed;inset:0;width:100%;height:100%;border:none';
    // Keep the untrusted app in an escaped attribute until the viewport is ready.
    app.dataset.preview=frame.srcdoc;
    const launch=page.createElement('script');
    launch.textContent=`addEventListener('DOMContentLoaded',()=>{
      const app=document.querySelector('iframe');
      function start(){
        if(!app.hasAttribute('data-preview'))return;
        if(!app.clientWidth||!app.clientHeight){requestAnimationFrame(start);return}
        app.srcdoc=app.dataset.preview;
        delete app.dataset.preview;
      }
      requestAnimationFrame(start);
    },{once:true});`;
    page.head.append(launch);
    page.body.append(app);
    const body=page.documentElement.outerHTML;
    if(!standalonePages.has(body))standalonePages.set(body,URL.createObjectURL(new Blob(['<!doctype html>',body],{type:'text/html;charset=utf-8'})));
    const url=standalonePages.get(body);
    window.open(url,'_blank','noopener,noreferrer');
    // Keep the isolated tab reloadable for the lifetime of this review.
   };
   group.append(full,tab);row.append(group);
  });
 }
 new MutationObserver(attach).observe(panels,{childList:true,subtree:true});
 attach();
})();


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

;(()=>{
 if(!['/359/Review','/363/Review'].includes(location.pathname)||typeof renderFrame!=='function')return;
 const original=renderFrame;
 const read='try{return f.frame.contentWindow.helioRead?.()||null}catch(e){return null}';
 const compatible='try{return f.frame.contentWindow.helioRead?.()||null}catch(e){return {value:f.text,seq:f.seq,composing:f.composing,focused:false}}';
 renderFrame=function(frame,src,pairs){
  // Use the last source-checked field event when the preview blocks direct reads.
  return original(frame,src.replace(read,compatible),pairs);
 };
 const info=document.querySelector('small');
 if(info)info.append(' This preview uses a chat compatibility fix for isolated frames. Scores use the original files.');
})();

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
