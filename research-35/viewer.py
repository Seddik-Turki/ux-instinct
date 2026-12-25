"""Only read projected colors and DOM. No model internals."""
from extra import *
def sample(canvas,kind='red'):
 return canvas.evaluate("""(e,kind)=>{
 const w=e.width,h=e.height,ctx=e.getContext('2d'),box=e.getBoundingClientRect();
 if(!ctx)return null;
 const d=ctx.getImageData(0,0,w,h).data;
 const background=kind==="red"?e.__hiddenMask:null;const is=(x,y)=>{if(x<0||x>=w||y<0||y>=h)return false;
 let i=(y*w+x)*4,r=d[i],g=d[i+1],b=d[i+2],a=d[i+3];
 if(background&&background.length===d.length&&Math.max(Math.abs(r-background[i]),Math.abs(g-background[i+1]),Math.abs(b-background[i+2]))<24)return false;return a>175&&(kind==='red'?r>g*1.8&&r>b*1.6&&r>78:g>r*1.4&&b>r*1.2&&g>55)};
 let all=[],sx=0,sy=0;
 for(let y=0;y<h;y++)for(let x=0;x<w;x++)if(is(x,y)){all.push([x,y]);sx+=x;sy+=y}
 if(!all.length)return null;
 sx/=all.length;sy/=all.length;
 let inner=all.filter(([x,y])=>is(x-1,y)&&is(x+1,y)&&is(x,y-1)&&is(x,y+1));
 if(!inner.length)inner=all;
 const dist=([x,y])=>(sx-x)**2+(sy-y)**2;
 const [x,y]=inner.reduce((a,b)=>dist(a)<dist(b)?a:b);
 const mask=[[0,0],[-6,0],[6,0],[0,-6],[0,6],[-10,0],[10,0],[0,-10],[0,10]].map(([dx,dy])=>is(Math.round(x+dx*w/box.width),Math.round(y+dy*h/box.height)));
 return {x:box.x+(x+.5)*box.width/w,y:box.y+(y+.5)*box.height/h,area:Math.round(all.length*box.width*box.height/(w*h)),mask}
 }""",kind)
def fullscreen(p,r):
 c=p.locator('canvas').first
 def full():return p.evaluate('!!document.fullscreenElement')
 def exit_full():
  if full():p.evaluate('document.exitFullscreen()')
  p.wait_for_timeout(320)
 def key(k):
  c.focus()
  p.keyboard.press(k)
  p.wait_for_timeout(400)
 r['available']=p.evaluate('document.fullscreenEnabled')
 key('Shift+f')
 r['modified_ignored']=not full()
 exit_full()
 key('f')
 r['f_enter']=full()
 if full():
  r['f_includes_model']=c.evaluate('e=>document.fullscreenElement.contains(e)')
  key('f')
  r['f_return']=not full()
  exit_full()
 btn=p.get_by_role('button',name=re.compile('full.?screen|expand view',re.I)).first
 if btn.count():
  btn.click()
  p.wait_for_timeout(420)
  r['action_enter']=full()
  if full():
   r['action_includes_model']=c.evaluate('e=>document.fullscreenElement.contains(e)')
   if btn.is_visible() and btn.evaluate('e=>document.fullscreenElement.contains(e)'):
    btn.click(timeout=1600)
    p.wait_for_timeout(420)
    r['action_exit']=not full()
   exit_full()
