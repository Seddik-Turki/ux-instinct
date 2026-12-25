(()=>{
 const proto=CanvasRenderingContext2D.prototype, map=new WeakMap();
 const lines=c=>{if(!map.has(c))map.set(c,[]);return map.get(c)};
 window.labels113=canvas=>lines(canvas);
 for(const name of ['clearRect','fillRect','fillText','strokeText']){
  const native=proto[name];
  proto[name]=function(...args){
   const c=this.canvas,rects=lines(c),m=this.getTransform();
   if(name.endsWith('Rect')){
    if(Math.abs(args[2]*m.a)>=c.width*.94&&Math.abs(args[3]*m.d)>=c.height*.94)rects.length=0;
   }else if(this.globalAlpha>.25&&String(args[0]).trim()){
    const [str,x,y]=args,t=this.measureText(str);
    const pts=[];
    for(const u of [-t.actualBoundingBoxLeft,t.actualBoundingBoxRight])
     for(const v of [-t.actualBoundingBoxAscent,t.actualBoundingBoxDescent])pts.push(new DOMPoint(x+u,y+v).matrixTransform(m));
    const l=Math.min(...pts.map(p=>p.x)),r=Math.max(...pts.map(p=>p.x)),top=Math.min(...pts.map(p=>p.y)),b=Math.max(...pts.map(p=>p.y));
    if(rects.length>300)rects.splice(0,200);
    rects.push({str:String(str).slice(0,60),l,r,top,b,angle:Math.round(Math.atan2(m.b,m.a)*180/Math.PI)});
   }
   return native.apply(this,args)
  }
 }
})()
