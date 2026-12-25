from repair import *
import base64
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 p=b.new_page()
 imgs=['data:image/png;base64,'+base64.b64encode(Path('show2-astra-nudge1'+str(i)+'.png').read_bytes()).decode() for i in range(2)]
 print(p.evaluate("""async srcs=>{
 const c=document.createElement('canvas'),ctx=c.getContext('2d')
 const [a,b]=await Promise.all(srcs.map(async s=>{const im=new Image(); im.src=s; await im.decode(); c.width=im.width;c.height=im.height;ctx.drawImage(im,0,0);return ctx.getImageData(0,0,c.width,c.height).data}))
 let xmin=c.width,xmax=0,ymin=c.height,ymax=0,n=0
 for(let i=0;i<a.length;i+=4) if(a[i]!==b[i]||a[i+1]!==b[i+1]||a[i+2]!==b[i+2]){let x=i/4%c.width,y=Math.floor(i/4/c.width);xmin=Math.min(x,xmin);xmax=Math.max(x,xmax);ymin=Math.min(y,ymin);ymax=Math.max(y,ymax);n++}
 return {xmin,xmax,ymin,ymax,n}
}""",imgs))
 b.close()
