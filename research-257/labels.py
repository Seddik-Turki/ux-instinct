from test import *
probe="""(()=>{
 const proto=CanvasRenderingContext2D.prototype;
 let labels=new Map(),frame=0;
 const tick=()=>{frame++;requestAnimationFrame(tick)};tick();
 for(const method of ['clearRect','fillRect']){
 const paint=proto[method];
 proto[method]=function(x,y,w,h){
 const t=this.getTransform();
 if(this.canvas===document.querySelector('canvas') && t.b===0&&t.c===0&&t.a*x+t.e<=0&&t.d*y+t.f<=0&&t.a*(x+w)+t.e>=this.canvas.width-1&&t.d*(y+h)+t.f>=this.canvas.height-1 && (method==='clearRect'||this.globalAlpha===1))labels.clear();
 return paint.apply(this,arguments)
 }}
 for(const name of ['fillText','strokeText']){
 const draw=proto[name];
 proto[name]=function(text,x,y,...args){
  const canvas=this.canvas;
  if(canvas.isConnected && canvas===document.querySelector('canvas') && String(text).trim() && this.globalAlpha>.1){
   const t=this.measureText(text),m=this.getTransform();
   const a=x-t.actualBoundingBoxLeft,b=x+t.actualBoundingBoxRight,c=y-t.actualBoundingBoxAscent,d=y+t.actualBoundingBoxDescent;
   const v=[[a,c],[a,d],[b,c],[b,d]].map(([x,y])=>m.transformPoint({x,y}));
   const X=v.map(p=>p.x),Y=v.map(p=>p.y);
   if(labels.size&&labels.values().next().value.frame!==frame)labels.clear();labels.set(JSON.stringify([String(text),x,y,m.e,m.f]),{text:String(text),frame,rect:[Math.min(...X),Math.min(...Y),Math.max(...X),Math.max(...Y)]})
  }
  return draw.call(this,text,x,y,...args)
 }}
 window.currentLabels=()=>{
  const c=document.querySelector('canvas'),all=[...labels.values()],last=Math.max(...all.map(a=>a.frame)),recent=all.filter(a=>a.frame===last);
  const pairs=[],clipped=[];
  recent.forEach(({text,rect:[x,y,r,b]},i)=>{
   if(x<0||y<0||r>c.width||b>c.height)clipped.push(text);
   for(const other of recent.slice(i+1)){
    let [l,t,u,v]=other.rect;
    if(Math.min(r,u)-Math.max(x,l)>1 && Math.min(b,v)-Math.max(y,t)>1)pairs.push([text,other.text])
   }
  });
  return {count:recent.length,pairs,clipped}
 }
})()"""
def run(tab,f,w,r):
 p=tab()
 p.set_default_timeout(5000)
 p.add_init_script(probe)
 p.reload(timeout=16000)
 p.wait_for_timeout(1000)
 def snap(key):
  c=p.locator('canvas:visible').first
  c.scroll_into_view_if_needed()
  p.wait_for_timeout(330)
  r[key]=p.evaluate('currentLabels()')
  p.screenshot(path=f.with_suffix('.'+str(w)+key+'.jpg'),quality=88)
 snap('initial')
 pt=settings(f.stem).get('point') if w==1280 else None
 if not pt:pt=locate(p)
 if not pt:return
 p.mouse.click(*pt[:2])
 snap('selected')
 r['point']=pt
 for i in range(6):p.keyboard.press('ArrowRight')
 p.wait_for_timeout(240)
 snap('moved')
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in sorted(out.glob('*.html')):
  if f.stem=='show1-astra-control':continue  # Verified shader link failure, see study 261
  if len(sys.argv)>1 and sys.argv[1] not in f.stem:continue
  for w in [320,390,768,1280]:
   dst=f.with_suffix('.labels'+str(w))
   if dst.exists():continue
   with application(b,f,w) as (tab,errors):
    r=dict(errors=errors,source=matches(f)['output'])
    try:run(tab,f,w,r)
    except Exception as e:r['issue']=repr(e)[:200]
    dst.write_text(json.dumps(r))
    print(f.stem,w,r.get('issue'),flush=True)
 b.close()
