// Single-sample ownership at CSS pixel centers, in visible painter order.
const W=hit.width,H=hit.height,ids=hit.ids=new Uint8Array(W*H);
function markFace(f){
 const p=f.p.map(q=>[cx+q[0]*scale,cy+q[1]*scale]);
 let lo=H,hi=0;
 for(const q of p){lo=Math.min(lo,q[1]);hi=Math.max(hi,q[1])}
 const stop=Math.min(H,Math.ceil(hi-.5)),xs=[];
 for(let y=Math.max(0,Math.ceil(lo-.5));y<stop;y++){
  const scan=y+.5;
  xs.length=0;
  for(let i=0,j=p.length-1;i<p.length;j=i++){
   const a=p[j],b=p[i];
   if((a[1]>scan)===(b[1]>scan))continue;
   xs.push(a[0]+(scan-a[1])*(b[0]-a[0])/(b[1]-a[1]));
  }
  if(xs.length>2)xs.sort((a,b)=>a-b);
  for(let i=0;i+1<xs.length;i+=2){
   const start=Math.max(0,Math.ceil(Math.min(xs[i],xs[i+1])-.5));
   const end=Math.min(W,Math.ceil(Math.max(xs[i],xs[i+1])-.5));
   if(start<end)ids.fill(f.id+1,y*W+start,y*W+end);
  }
 }
}
faces.sort((a,b)=>a.d-b.d);
for(const f of faces){
 path(ctx,f.p);
 ctx.fillStyle=ctx.strokeStyle=f.c;ctx.lineWidth=.45;ctx.fill();ctx.stroke();
 markFace(f);
}
