from visual_audit import *
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 p=b.new_page(viewport={'width':900,'height':1190})
 for j in range(4):
  pairs4=list(pairs.items())[j*12:(j+1)*12:3]
  if not all((dest/(u+'.jpg')).exists() for _,ids in pairs4 for u in ids):continue
  s='<style>body{margin:0;font:14px monospace;background:#ddd}img{width:448px;margin-right:2px}div{height:297px}</style>'
  for k,ids in pairs4:
   s+='<div>'+k+'<br>'+''.join('<img src="data:image/jpeg;base64,'+base64.b64encode((dest/(u+'.jpg')).read_bytes()).decode()+'">' for u in ids)+'</div>'
  p.set_content(s)
  p.screenshot(path=str(dest/f'contact{j}.jpg'),quality=92)
 b.close()
