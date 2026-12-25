async()=>{
 if(!window.indexedDB || !(await indexedDB.databases()).some(v=>v.name==='loom-costume-shop'))return null;
 const req=r=>new Promise((res,rej)=>{r.onsuccess=()=>res(r.result);r.onerror=rej});
 const db=await req(indexedDB.open('loom-costume-shop')),data={};
 for(const n of db.objectStoreNames){
 const store=db.transaction(n).objectStore(n);
 const [ks,vs]=await Promise.all([req(store.getAllKeys()),req(store.getAll())]);
 data[n]={path:store.keyPath,rows:ks.map((k,i)=>[k,vs[i]])}
 }
 db.close();return data
}
