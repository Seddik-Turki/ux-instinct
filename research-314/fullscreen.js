;(()=>{
 const panels=document.getElementById('panels');
 if(!panels)return;
 const style=document.createElement('style');
 style.textContent=`
 #panels .screenActions{display:inline-flex;gap:4px;align-items:stretch}
 #panels .screenActions button{display:inline-flex;align-items:center;justify-content:center;gap:6px;padding:8px 10px;min-height:38px}
 #panels .screenActions .goFull{background:#232c2b;color:white;border-color:#232c2b}
 #panels .screenActions .goFull:hover{background:#394945}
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
     explain('Full screen is unavailable here. Use the arrow beside Full screen '+label+' to open a new tab.');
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
    app.srcdoc=frame.srcdoc;
    page.body.append(app);
    const url=URL.createObjectURL(new Blob(['<!doctype html>',page.documentElement.outerHTML],{type:'text/html;charset=utf-8'}));
    window.open(url,'_blank','noopener,noreferrer');
    setTimeout(()=>URL.revokeObjectURL(url),60000);
   };
   group.append(full,tab);row.append(group);
  });
 }
 new MutationObserver(attach).observe(panels,{childList:true,subtree:true});
 attach();
})();
