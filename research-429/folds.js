// Keep edit history private to this tab. One durable register per movable part.
function foldKey(book,i){return book.id+".fold."+i}
function readFold(book,i){
 const entry=storageRead(foldKey(book,i));
 return Number.isFinite(entry?.value)&&typeof entry.id==="string"?entry:null;
}
function mergeFold(project,i){
 const s=states[project],entry=readFold(books[project],i);
 if(!entry||s.p.ids[i]===entry.id)return false;
 if(current===project){
  const g=gesture||keyGesture;
  if(g&&g.index===i&&g.kind!=="orbit")cancelGesture();
  else if(g?.before)g.before[i]=entry.value;
 }
 s.p.ids[i]=entry.id;
 s.angles[i]=entry.value;
 for(const stack of ["past","future"])s.p[stack]=s.p[stack].filter(action=>action.i!==i);
 return true;
}
function refreshFolds(){
 let changed=false;
 states.forEach((s,j)=>{for(const i of [0,1])if(mergeFold(j,i)&&current===j)changed=true});
 if(changed)syncPose();
}
window.addEventListener("storage",e=>{if(e.key?.startsWith(prefix)&&e.key.includes(".fold."))refreshFolds()});
window.addEventListener("focus",refreshFolds);
window.addEventListener("pageshow",refreshFolds);
function persistFold(i,value){
 const s=states[current],id=uid();
 s.angles[i]=value;
 s.p.ids[i]=id;
 storageWrite(foldKey(books[current],i),{value,id});
}
function commitPose(before){
 const s=states[current];
 const changed=[0,1].filter(i=>before[i]!==s.angles[i]);
 for(const i of changed){
  if(mergeFold(current,i))continue;
  s.p.past.push({i,from:before[i],to:s.angles[i]});
  if(s.p.past.length>150)s.p.past.shift();
  s.p.future.length=0;
  persistFold(i,s.angles[i]);
 }
 refreshFolds();syncPose();
}
function poseHistory(dir){
 if(gesture||keyGesture)cancelGesture();
 const s=states[current],undo=dir<0;
 const from=undo?s.p.past:s.p.future,to=undo?s.p.future:s.p.past;
 const action=from.at(-1);
 if(!action)return;
 if(mergeFold(current,action.i)){syncPose();return}
 from.pop();to.push(action);
 persistFold(action.i,undo?action.from:action.to);
 syncPose();
}
