from scan import *
import base64
with browser() as b:
 for kind,h,w in [('pins',462,213),('0',184,310)]:
  p=b.new_page(viewport={'width':4*w,'height':h*2},offline=True)
  html=f'<style>body{{margin:0}}div{{float:left;width:{w}px;height:{h}px;overflow:hidden}}img{{width:100%}}</style>'
  for i in range(8):html+='<div><img src="data:image/jpeg;base64,'+base64.b64encode(Path(f'{i}-{kind}.jpg').read_bytes()).decode()+'"></div>'
  p.set_content(html);p.screenshot(path=kind+'.jpg',quality=94)
