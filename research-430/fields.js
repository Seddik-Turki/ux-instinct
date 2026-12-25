function fieldKey(b,n,kind){return b.id+".field."+n.id+"."+kind}
function loadFields(b,n,update){
 for(const kind of ["story","notes"]){
  const incoming=storageRead(fieldKey(b,n,kind));
  if(!incoming?.items?.[incoming.at])continue;
  const old=n[kind];
  if(old.items[old.at].r===incoming.items[incoming.at].r)continue;
  n[kind]=incoming;
  if(update)update(kind);
 }
}
function saveWriting(i,kind){
 const b=books[i],w=states[i].w,n=w.nodes[w.at];
 if(kind)storageWrite(fieldKey(b,n,kind),n[kind]);
 storageWrite(b.id+".writing",w);
}
window.addEventListener("storage",e=>{
 if(!e.key?.startsWith(prefix)||!e.newValue)return;
 books.forEach((b,i)=>{
  const w=states[i].w,n=w.nodes[w.at];
  if(e.key.startsWith(prefix+b.id+".field."+n.id+"."))loadFields(b,n,k=>syncWriting(i,k));
 });
});
