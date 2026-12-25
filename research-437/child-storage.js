// Confine nested editors to the same simulated local store as their own app.
(()=>{
 const api=Object.getOwnPropertyDescriptor(HTMLIFrameElement.prototype,'srcdoc');
 const peers=new Map(),storage=window.localStorage;
 let childWrite=false;addEventListener('preview-parent-write',e=>{if(!childWrite)for(const [f,channel] of peers)if(f.isConnected)f.contentWindow?.postMessage({channel,op:'set',key:e.detail[0],value:e.detail[1]},'*')});
 function entries(){return Array.from({length:storage.length},(_,i)=>{let k=storage.key(i);return [k,storage.getItem(k)]})}
 function install(seed,channel){Object.defineProperty(navigator,'locks',{value:undefined});
  const map=new Map(seed);
  function update(op,key,value){
   if(op==='set')map.set(key,value);
   else if(op==='delete')map.delete(key);
   else if(op==='clear')map.clear()
  }
  function change(op,k,v){
   const key=String(k),value=String(v);
   update(op,key,value);
   parent.postMessage({channel,op,key,value},'*')
  }
  Object.defineProperty(window,'localStorage',{value:new Proxy({
   get length(){return map.size},key(i){return [...map.keys()][i]??null},
   getItem(k){return map.get(String(k))??null},setItem(k,v){change('set',k,v)},
   removeItem(k){change('delete',k)},clear(){change('clear')}
  },{
   ownKeys:()=>[...map.keys()],
   getOwnPropertyDescriptor:(obj,key)=>map.has(key)?{enumerable:true,configurable:true,value:map.get(key),writable:true}:undefined,
   get:(obj,key)=>Reflect.has(obj,key)?Reflect.get(obj,key):map.get(key)
  })});
  addEventListener('message',e=>{if(e.source===parent&&e.data?.channel===channel)update(e.data.op,e.data.key,e.data.value)})
 }
 Object.defineProperty(HTMLIFrameElement.prototype,'srcdoc',{...api,set(html){
  const channel='local-preview-'+crypto.randomUUID();
  peers.set(this,channel);
  const seed=JSON.stringify(entries()).replaceAll('<','\\u003c');
  const script='<script>('+install.toString()+')('+seed+','+JSON.stringify(channel)+')<\/script>';
  const src=String(html),doctype=src.match(/^\s*<!doctype[^>]*>/i)?.[0]||'';
  api.set.call(this,doctype+script+src.slice(doctype.length))
 }});
 addEventListener('message',e=>{
  const d=e.data;
  if(!d||typeof d.channel!=='string'||!d.channel.startsWith('local-preview-'))return;
  for(const [f,ch] of peers){
   if(!f.isConnected){peers.delete(f);continue}
   if(e.source!==f.contentWindow||d.channel!==ch)continue;
   if(typeof d.key!=='string'||typeof d.value!=='string')return;
   if(d.op==='set'){childWrite=true;try{storage.setItem(d.key,d.value)}finally{childWrite=false}}
   else if(d.op==='delete')storage.removeItem(d.key);
   else if(d.op==='clear')storage.clear();
   else return;
   for(const [other,channel] of peers)if(other!==f&&other.isConnected)other.contentWindow?.postMessage({channel,op:d.op,key:d.key,value:d.value},'*');
   return
  }
 })
})();


