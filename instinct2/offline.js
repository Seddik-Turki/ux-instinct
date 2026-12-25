(()=>{
// Opaque-origin offline panels use temporary per-panel storage.
for (const prop of ['localStorage','sessionStorage']){
 let data=new Map();
 const storage={getItem:k=>data.get(String(k))??null,setItem(k,v){data.set(String(k),String(v))},removeItem(k){data.delete(String(k))},clear(){data.clear()},key:i=>[...data.keys()][i]??null,get length(){return data.size}}
 Object.defineProperty(window,prop,{value:storage});
}
for(const method of ['pushState','replaceState']){
 const native=history[method].bind(history)
 history[method]=(state,title,url)=>{
  try{return native(state,title,url)}
  catch(e){if(e.name!=='SecurityError')throw e;return native(state,title,'#'+encodeURIComponent(String(url)))}
 }
}
})();
