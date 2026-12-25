from extra import *
def probe(tab,r):
 p=tab()
 c=p.locator('canvas').first
 def size():
  return c.evaluate("""c=>{
  const w=c.width,h=c.height,box=c.getBoundingClientRect(),sx=box.width/w,sy=box.height/h;
  let x0=w,x1=0,y0=h,y1=0,n=0,d=c.getContext('2d').getImageData(0,0,w,h).data;
  for(let i=3;i<d.length;i+=4)if(d[i]>180 && Math.min(d[i-3],d[i-2],d[i-1])<205){
   let x=(i-3)/4%w,y=Math.floor(i/4/w);
   x0=Math.min(x,x0);y0=Math.min(y,y0);x1=Math.max(x,x1);y1=Math.max(y,y1);n++
  }
  return {width:Math.round((1+x1-x0)*sx),height:Math.round((1+y1-y0)*sy),canvas_width:Math.round(box.width),screen_percent:+(100*n*sx*sy/innerWidth/innerHeight).toFixed(2),clipped:x0===0||y0===0||x1===w-1||y1===h-1}
  }""")
 r['rest']=size()
 slide=p.locator('input[type=range]').first
 slide.press('End')
 p.wait_for_timeout(350)
 r['exploded']=size()
 p.locator('.pick').nth(1).focus()
 p.keyboard.press('Space')
 p.wait_for_timeout(250)
 r['focus']=p.evaluate('document.activeElement.tagName')
 p.keyboard.press('Tab')
 r['next']=p.evaluate("document.activeElement.getAttribute('aria-label')||document.activeElement.innerText.slice(0,40)")
if __name__=='__main__':run_suite('axis',probe)


