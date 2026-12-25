"""Check whether the framed amber cap reaches a canvas edge during orbit."""
from form_probe import *
def margin(c):
 return c.evaluate("""e=>{
 const w=e.width,h=e.height,d=e.getContext('2d').getImageData(0,0,w,h).data;
 let left=w,right=0,top=h,bottom=0,n=0;
 for(let i=0;i<d.length;i+=4){
 let r=d[i],g=d[i+1],b=d[i+2];
 if(d[i+3]>180&&r>95&&r>g*1.2&&g>r*.54&&g>b*1.6){
 const x=i/4%w,y=Math.floor(i/4/w);
 left=Math.min(left,x);right=Math.max(right,x);top=Math.min(top,y);bottom=Math.max(bottom,y);n++}}
 if(!n) return null;
 return [left,top,w-1-right,h-1-bottom].map(k=>Math.round(k/devicePixelRatio))}""")
def run(ctx,f,w):
 p,fr,errors=mount(ctx,f,w)
 c=fr.locator('canvas')
 fr.locator('button.row').first.click()
 fr.locator('#frame').click()
 p.wait_for_timeout(1300)
 c.scroll_into_view_if_needed()
 r=c.bounding_box()
 data={'start':margin(c)}
 for i,(dx,dy) in enumerate([(.27,.24),(-.21,.17),(.11,-.35)]):
  x,y=r['x']+r['width']/2,r['y']+r['height']/2
  p.mouse.move(x,y)
  p.mouse.down()
  p.mouse.move(x+dx*r['width'],y+dy*r['height'],steps=6)
  p.mouse.up()
  p.wait_for_timeout(430)
  data['move'+str(i+1)]=margin(c)
 p.close()
 return data
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 results={}
 for d in ['cross','revision']:
  for f in sorted((root.parent/d/'pilot').glob('parts-*.html')):
   if 'draft' in f.name:continue
   for w in (390,1280):
    ctx=b.new_context(offline=True,viewport=dict(width=w,height=860))
    k=f.stem+str(w)
    results[k]=run(ctx,f,w)
    print(k,[min(x) if x else None for x in results[k].values()],flush=True)
    ctx.close()
 b.close()
 (root/'clip-results.json').write_text(json.dumps(results,indent=2))
