/* A reference for plain text only. No automatic merging across rich text annotations. */
const splitter=typeof Intl.Segmenter==='function'?new Intl.Segmenter(undefined,{granularity:'grapheme'}):null;
function letters(s){return Array.from(splitter.segment(s),part=>part.segment)}
function patch(base, text) {
  const a=letters(base), b=letters(text);
  let i=0,j=0;
  while(i<Math.min(a.length,b.length)&&a[i]===b[i])i++;
  while(j<Math.min(a.length,b.length)-i&&a[a.length-j-1]===b[b.length-j-1])j++;
  return {start:i,end:a.length-j,insert:b.slice(i,b.length-j)};
}
function reconcile(base,local,latest) {
  if(local===base||local===latest)return {kind:'unchanged',text:latest};
  if(latest===base)return {kind:'saved',text:local};
  if(!splitter)return {kind:'copy',text:latest,copy:local};
  const [p,q]=[patch(base,local),patch(base,latest)].sort((a,b)=>a.start-b.start);
  // When ranges overlap or touch, no automatic order is assumed.
  if(p.end>=q.start)return {kind:'copy',text:latest,copy:local};
  const v=letters(base);
  return {kind:'merged',text:v.slice(0,p.start).concat(p.insert,v.slice(p.end,q.start),q.insert,v.slice(q.end)).join('')};
}
async function commit(storage,locks,key,base,local) {
  if(!locks)throw Error('Storage lock unavailable');
  return locks.request(key,()=>{
    const raw=storage.getItem(key);
    if(raw===null)throw Error('Record missing');
    const next=JSON.parse(raw);
    if(!Number.isSafeInteger(next.version)||typeof next.text!=='string'||!Array.isArray(next.copies))throw Error('Unknown format');
    const result=reconcile(base,local,next.text);
    const added=result.kind==='copy'&&!next.copies.some(c=>c.text===result.copy&&c.base===base);
    if(added)next.copies.push({base,text:result.copy});
    if(next.text!==result.text||added){
      if(next.version===Number.MAX_SAFE_INTEGER)throw Error('Version overflow');
      next.version++;
      next.text=result.text;
      storage.setItem(key,JSON.stringify(next));
    }
    return {state:next,kind:result.kind};
  });
}
