// Each tab owns its undo and redo stacks, per edition and prose field.
const privateHistory=new Map();
function historyId(p,id,f){return JSON.stringify([p.id,id,f])}
function difference(old,next){
 let a=0,b=old.length,c=next.length;
 while(a<b&&a<c&&old[a]===next[a])a++;
 while(b>a&&c>a&&old[b-1]===next[c-1]){b--;c--}
 return {a,b,text:next.slice(a,c)};
}
function rebaseStack(base,current,stack){
 if(base===current)return stack;
 const remote=difference(base,current),result=[];
 // Work backward, stopping before any ambiguous or overlapping inverse.
 for(let j=stack.length-1;j>=0;j--){
  const snap=stack[j],local=difference(base,snap.value);
  let start=local.a,end=local.b;
  if(local.b<remote.a){
   // Entire local edit precedes the incoming change.
  }else if(remote.b<local.a){
   const shift=remote.text.length-(remote.b-remote.a);
   start+=shift;end+=shift;
  }else break;
  if(current.slice(start,end)!==base.slice(local.a,local.b))break;
  const value=current.slice(0,start)+local.text+current.slice(end);
  const offset=start+local.text.length;
  result.unshift({value,selection:[offset,offset]});
  current=value;base=snap.value;
  Object.assign(remote,difference(base,current))
 }
 return result
}
function personalField(p,id,f){
 const h=getField(p,id,f),key=historyId(p,id,f),local=privateHistory.get(key);
 h.undo=[];h.redo=[];
 if(local){
  h.undo=rebaseStack(local.value,h.value,local.undo);
  h.redo=rebaseStack(local.value,h.value,local.redo);
  h.barrier=local.barrier||local.rev!==h.rev;
 }else h.barrier=h.rev!=="initial";
 return h
}
function commitPersonal(p,id,f,h){
 trimHistory(h);
 privateHistory.set(historyId(p,id,f),clone(h));
 const {barrier,...field}=h;
 put(p,branchKey(id,f),{...field,undo:[],redo:[]})
}
