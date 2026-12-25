() => {
 const svg=document.querySelector('[data-part]').closest('svg'),rect=svg.getBoundingClientRect();
 const parts={a:[],b:[]};
 for(let x=Math.max(1,Math.round(rect.left)+1);x<Math.min(innerWidth,rect.right);x+=2){
  for(let y=Math.max(1,Math.round(rect.top)+1);y<Math.min(innerHeight,rect.bottom);y+=2){
   const id=document.elementFromPoint(x,y)?.closest('[data-part]')?.dataset.part;
   if(parts[id])parts[id].push([x,y]);
  }
 }
 const result={};
 for(const [key,points] of Object.entries(parts)){
  if(!points.length){result[key]={area:0}; continue}
  const x=points[Math.floor(points.length/2)][0];
  const rows=points.filter(pt=>pt[0]===x).map(pt=>pt[1]);
  const runs=[];
  for(const y of rows){
   if(!runs.length||runs.at(-1).at(-1)+2!==y)runs.push([]);
   runs.at(-1).push(y);
  }
  const ys=runs.sort((a,b)=>b.length-a.length)[0];
  result[key]={area:points.length*4,span:2*ys.length,point:[x,ys[Math.floor(ys.length*.25)]]}
 }
 return result
}
