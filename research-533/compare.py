from ui import *
import base64
with browser() as b:
 p=b.new_page(viewport={'width':900,'height':720},offline=True)
 for j in [0,4]:
  s='<style>body{margin:0}img{width:320px;position:absolute;top:-30px;left:-12px}div{float:left;position:relative;overflow:hidden;width:225px;height:180px}</style>'
  for i in range(j,j+4):
   for tag in ['before','after','pattern','wood']:
    alt='alternate-' if i==6 and tag in ['pattern','wood'] else ''
    s+='<div><img src="data:image/png;base64,'+base64.b64encode(Path(f'{i}-{alt}{tag}.png').read_bytes()).decode()+'"></div>'
  p.set_content(s);p.screenshot(path=f'pair{j}.jpg',quality=90)
