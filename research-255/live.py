import json,sys
from pathlib import Path
sys.path.insert(0,str(Path('../research-253').resolve()))
from scout import *
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 p=b.new_page(viewport=dict(width=1430,height=1080))
 p.goto('http://127.0.0.1:48731/255/Review')
 checks=[]
 for j in range(2):
  p.click('#solo'+'AB'[j])
  box=p.locator('#panels>section>iframe').nth(j)
  box.scroll_into_view_if_needed()
  fr=box.content_frame
  btn=fr.locator('#shift-test')
  btn.click(timeout=6000)
  p.wait_for_timeout(540)
  assert btn.inner_text()=='Cancel test'
  pt=locate(fr) if hasattr(fr,'screenshot') else None
  c=fr.locator('canvas').first
  canvas=c.bounding_box()
  im=Image.open(io.BytesIO(c.screenshot())).convert('RGB')
  points=[(x,y) for x in range(0,im.width,2) for y in range(0,im.height,2) if (lambda r,g,b:b>r+39 and b>g+18 and b>145)(*im.getpixel((x,y)))]
  x,y=[sorted(v[i] for v in points)[len(points)//2]+canvas[k] for i,k in enumerate(['x','y'])]
  def pos():return fr.locator('tr').filter(has_text='Blue pyramid').inner_text().splitlines()[-1]
  start=pos()
  p.mouse.move(x,y)
  p.mouse.down()
  p.mouse.move(x+32,y+4,steps=1)
  p.wait_for_timeout(480)
  assert btn.inner_text()=='Reset shift'
  preview=pos()
  assert preview!=start,(start,preview)
  assert abs(c.bounding_box()['y']-canvas['y']-52)<1
  p.mouse.up()
  p.wait_for_timeout(360)
  end=pos()
  adjust=p.evaluate('j=>sides[index]===j',j)
  checks.append([adjust,start,preview,end])
  print(checks[-1],flush=True)
  assert (end==preview)==adjust
  btn.click()
  assert btn.inner_text()=='Shift on next drag'
 b.close()
 Path('live.json').write_text(json.dumps(checks))
