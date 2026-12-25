from ui import *
import base64
with browser() as b:
 p=b.new_page(viewport={'width':1024,'height':688},offline=True)
 for j in [0,4]:
  s='<style>body{margin:0}img{width:512px;height:344px;vertical-align:top}</style>'
  for f in files[j:j+4]:
   s+='<img src="data:image/jpeg;base64,'+base64.b64encode((root/'frames'/(f.stem+'-1280.jpg')).read_bytes()).decode()+'">'
  p.set_content(s);p.screenshot(path=f'views{j}.jpg',quality=90)
