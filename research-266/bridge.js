const sources266=new WeakMap();
addEventListener('message',e=>{const fn=sources266.get(e.source);if(fn)fn(e.data)});
function paired(section,first,src,reopen,side){
 const group=document.createElement('div');
 group.className='row';
 const writer=document.createElement('button'),notes=document.createElement('button'),status=document.createElement('span');
 writer.textContent='Chat tab';notes.textContent='Open notes tab';
 status.setAttribute('role','status');status.style.fontSize='13px';
 group.append(writer,notes,status);section.append(group);
 let frames=[],saved=[],active=0,closing=false,timer;
 function pressed(i){
  active=i;
  frames.forEach((f,j)=>{f.style.display=j===i?'':'none';f.inert=j!==i});
  writer.setAttribute('aria-pressed',String(i===0));
  notes.setAttribute('aria-pressed',String(i===1));
 }
 function attach(i){
  const f=first.cloneNode(false);f.title=side+' · '+(i?'Notes tab':'Chat tab');
  frames[i]=f;section.append(f);
  sources266.set(f.contentWindow,msg=>{
   if(!section.isConnected||!msg||!['write266','flushed266'].includes(msg.type)||!Array.isArray(msg.pairs)||!msg.pairs.every(a=>Array.isArray(a)&&a.length===2&&a.every(t=>typeof t==='string')))return;
   saved=msg.pairs;
   if(msg.type==='flushed266'&&closing){
    if(i===0&&frames[1]){frames[1].contentWindow.postMessage({type:'close266',pairs:saved},'*');return}
    clearTimeout(timer);
    for(const old of frames){sources266.delete(old.contentWindow);old.remove()}
    frames=[];closing=false;reopen.disabled=writer.disabled=notes.disabled=false;
    notes.textContent='Open notes tab';
    attach(0);pressed(0);status.textContent='Reopened';
   }else if(!closing&&frames[1-i]){
    frames[1-i].contentWindow.postMessage({type:'sync266',pairs:saved},'*');
   }
  });
  renderFrame(f,src.replace('__START_CHAT_266__',i?'false':'true'),saved);
 }
 writer.onclick=()=>{pressed(0);status.textContent=''};
 notes.onclick=()=>{if(!frames[1]){attach(1);notes.textContent='Notes tab'}pressed(1);status.textContent=''};
 reopen.onclick=()=>{
  if(closing)return;
  closing=true;reopen.disabled=writer.disabled=notes.disabled=true;
  status.textContent='Reopening…';
  frames[0].contentWindow.postMessage({type:'close266'},'*');
  timer=setTimeout(()=>{closing=false;writer.disabled=notes.disabled=reopen.disabled=false;status.textContent='Could not reopen. Try again.'},4000)
 };
 attach(0);pressed(0)
}
