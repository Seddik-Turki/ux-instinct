// Gallery only. A narrow in-memory adapter for these two saved Loom pages.
// Native browser measurements are captured separately.
(()=>{
 const key='__loom_records__';
 let stores=JSON.parse(localStorage.getItem(key)||'{}');
 const save=()=>localStorage.setItem(key,JSON.stringify(stores));
 const clone=x=>structuredClone(x);
 const fire=r=>r.onsuccess?.({target:r});
 const database={
  close(){},
  createObjectStore(name,opts={}){stores[name]={path:opts.keyPath,rows:[]};return {createIndex(){}}},
  transaction(){
   const tasks=[];
   const tx={abort(){tasks.length=0;tx.onabort?.()},objectStore(name){
    const store=stores[name];
    const rows=store.rows;
    function enqueue(action){const r={};tasks.push(()=>{r.result=clone(action());fire(r)});return r}
    function put(obj,k){
     const v=clone(obj);
     return enqueue(()=>{k=k??v[store.path]??(Math.max(0,...rows.map(p=>Number(p[0])||0))+1);const existing=rows.find(p=>p[0]===k);if(existing)existing[1]=v;else rows.push([k,v]);return k})
    }
    return {get:k=>enqueue(()=>rows.find(p=>p[0]===k)?.[1]),getAll:()=>enqueue(()=>rows.map(p=>p[1])),put,add:put,
     delete:k=>enqueue(()=>{const i=rows.findIndex(p=>p[0]===k);if(i>=0)rows.splice(i,1)}),
     index(path){return {getAll:k=>enqueue(()=>rows.filter(p=>p[1][path]===k).map(p=>p[1])),getKey:k=>enqueue(()=>rows.find(p=>p[1][path]===k)?.[0])}},
     openCursor(){const req={};let n=0;const step=()=>{const cell=rows[n++];req.result=cell?{key:cell[0],value:clone(cell[1]),update:v=>put(v,cell[0]),continue(){tasks.push(step)}}:null;fire(req)};tasks.push(step);return req}
    }
   }};
   queueMicrotask(()=>{while(tasks.length)tasks.shift()();save();tx.oncomplete?.({target:tx})});
   return tx
  }
 };
 Object.defineProperty(window,'indexedDB',{value:{open(){const req={result:database};setTimeout(()=>{if(!Object.keys(stores).length)req.onupgradeneeded?.({target:req});fire(req)},0);return req}}});
 Object.defineProperty(window,'BroadcastChannel',{value:class {postMessage(){} close(){}}});
})();
