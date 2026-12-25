"""Project visible colors back to real touch coordinates. Never read private renderer state."""
from lab import *
import sys
def pixels(canvas):
 return canvas.evaluate("""e=>{
 const w=e.width,h=e.height,d=e.getContext('2d').getImageData(0,0,w,h).data;
 let lo=w,hi=0,t=h,b=0,n=0,pts=[];
 for(let i=0;i<d.length;i+=4){
 let r=d[i],g=d[i+1],blue=d[i+2];
 if(blue>r*1.28&&g>r*1.19&&blue>g&&r>28&&d[i+3]>190){
 const x=i/4%w,y=Math.floor(i/4/w);lo=Math.min(lo,x);hi=Math.max(hi,x);t=Math.min(t,y);b=Math.max(b,y);n++;pts.push(i/4)}}
 if(n<12)return null;
 let center=pts[Math.floor(n*.48)];
 return {count:n,x:(center%w)/w,y:Math.floor(center/w)/h,portion:n/(w*h),margin:Math.min(lo,t,w-1-hi,h-1-b)/devicePixelRatio}
}""")
def test(p,fr):
 l=fr.locator
 c=l('canvas')
 names=l('button.name')
 eyes=l('button.eye')
 def selected():
  return ' '.join(l('button.name[aria-pressed=true]').all_inner_texts()).lower()
 def tap(point):
  c.scroll_into_view_if_needed()
  r=c.bounding_box()
  p.touchscreen.tap(r['x']+point['x']*r['width'],r['y']+point['y']*r['height'])
  p.wait_for_timeout(180)
 def snap():
  p.wait_for_timeout(400)
  return pixels(c)
 start=snap()
 assert start,'blue object not visible'
 before=c.evaluate('e=>e.toDataURL()')
 names.nth(2).click()
 p.wait_for_timeout(280)
 visual=c.evaluate('e=>e.toDataURL()')!=before
 r=dict(canvas_changed_on_tree_pick=visual,visible_entries=names.count(),tree_selected='folded' in selected(),blue_area=start['count'])
 tap(start)
 r['touch_selected']='spindle' in selected()
 r['detail_agrees']='spindle' in l('#title,h3').first.text_content().lower()
 eyes.nth(3).click()
 r['hidden']=snap() is None
 names.nth(1).click()
 tap(start)
 r['no_hidden_pick']='spindle' not in selected()
 eyes.nth(3).click()
 l('#fit').click()
 p.set_viewport_size(dict(width=p.viewport_size['width']-30,height=810))
 point=snap()
 tap(point)
 r['resized_pick']='spindle' in selected()
 c.scroll_into_view_if_needed()
 bounds=c.bounding_box()
 x,y=bounds['x']+point['x']*bounds['width'],bounds['y']+point['y']*bounds['height']
 p.mouse.move(x,y)
 p.mouse.down()
 p.mouse.move(x+63,y-47,steps=8)
 p.mouse.up()
 p.wait_for_timeout(180)
 r['drag_preserves']='spindle' in selected()
 l('#fit').click()
 base=snap()
 for index in [0,1,2,4]:
  eyes.nth(index).click()
 l('#fit').click()
 only=snap()
 r['one_visible']=only is not None
 if only and base:
  r['fit_area_ratio']=round(only['portion']/base['portion'],2)
  r['edge_clearance']=round(only['margin'],1)
  r['framed_position']=[round(only['x'],2),round(only['y'],2)]
 eyes.nth(3).click()
 l('#fit').click()
 r['empty_no_blue']=snap() is None
 eyes.nth(3).click()
 l('#fit').click()
 r['returns_after_empty']=snap() is not None
 return r
if __name__=='__main__':run('museum',dict(geometry=test),filter_names=sys.argv[1:])
