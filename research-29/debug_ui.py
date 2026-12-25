from validate import *
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 p=b.new_page(offline=True,viewport=dict(width=390,height=850))
 p.on('pageerror',lambda e:print('ERR',str(e.stack)[:290]))
 p.add_init_script("""const draw=CanvasRenderingContext2D.prototype.drawImage;
 CanvasRenderingContext2D.prototype.drawImage=function(img,...args){if(!img.width||!img.height)console.log('ZERO',innerWidth,innerHeight,this.canvas.clientWidth,this.canvas.clientHeight,document.visibilityState,document.readyState);return draw.call(this,img,...args)}""")
 p.on('console',lambda e:print(e.text[:100]) if 'ZERO' in e.text else None)
 p.goto((root/'Review.html').as_uri())
 p.select_option('#trial','2')
 for sel in ['#soloA','#soloB','#both','#soloA','#reset']:
  print(sel)
  p.click(sel)
  p.wait_for_timeout(420)
  for f in p.frames[1:]:
   print(f.evaluate("()=>[innerWidth,innerHeight,document.querySelector('canvas')?.width,document.querySelector('canvas')?.height]"))
 b.close()

