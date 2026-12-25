// All submitted faces face the eye. Emit the far half-space first.
// Split straddling polygons while retaining original seam and hit geometry.
function depthOrder(input) {
 const ordered=[];
 function walk(items) {
  if(items.length<2){ordered.push(...items);return}
  const pivot=items[items.length>>1], origin=pivot.points[0];
  const unit=mul(pivot.normal,1/Math.hypot(...pivot.normal));
  const behind=[],plane=[],front=[];
  for(const f of items){
   const poly=f.poly;
   const ds=poly.map(p=>dot(sub(p,origin),unit));
   const low=Math.min(...ds),high=Math.max(...ds);
   if(low>=-1e-7){(high<=1e-7?plane:front).push(f);continue}
   if(high<=1e-7){behind.push(f);continue}
   const pos=[],neg=[];
   for(let i=0;i<poly.length;i++){
    const j=(i+1)%poly.length,a=poly[i],b=poly[j],x=ds[i],y=ds[j];
    if(x>=0)pos.push(a);
    if(x<=0)neg.push(a);
    if(x*y<0){
     const p=add(a,mul(sub(b,a),x/(x-y)));
     pos.push(p);neg.push(p)
    }
   }
   for(const [poly,group] of [[pos,front],[neg,behind]])
    group.push({...f,poly,cut:poly.map(projectPoint)});
  }
  if(!plane.length)throw Error('No dividing face');
  walk(behind);ordered.push(...plane);walk(front)
 }
 walk(input);return ordered;
}
