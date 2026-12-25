(()=>{const key='Folio replay notes';let queue=Promise.resolve();
const db={transaction(name,mode){
 if(name!=='notes')throw new Error('Only notes are supported')
 const req={},tx={objectStore(){return {getAll(){return req},put(row){if(mode!=='readwrite')throw new Error();rows.set(row.id,structuredClone(row))}}},abort(){aborted=true}}
 let rows,aborted=false;
 queue=queue.then(()=>new Promise(done=>setTimeout(()=>{
 try{rows=new Map(JSON.parse(localStorage.getItem(key)||'[]').map(x=>[x.id,x]));req.result=structuredClone(Array.from(rows.values()));req.onsuccess();if(aborted)throw new Error();if(mode==='readwrite')localStorage.setItem(key,JSON.stringify(Array.from(rows.values())));tx.oncomplete()}catch(e){tx.error=e;tx.onabort()}finally{done()}
 },0)))
 return tx
}};
Object.defineProperty(window,'indexedDB',{value:{open(name){const req={result:db};setTimeout(()=>req.onsuccess(),0);return req}}})
})();
