from pathlib import Path
import sys
sys.path.insert(0,str(Path.cwd().parent/'research-307'))
from common import *
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 with application(b,out/'show1-astra-control.html',568) as (tab,errors):
  p=tab()
  p.set_viewport_size(dict(width=568,height=320))
  p.wait_for_timeout(950)
  print(p.evaluate("""()=>{const e=document.querySelector('h2'),nav=document.querySelector('.camera-bar'),r=new Range()
  r.selectNodeContents(e)
  let a=r.getBoundingClientRect(),q=nav.getBoundingClientRect()
  return [a.right,a.top,a.bottom,q.left,q.top,q.bottom,getComputedStyle(nav).backgroundColor,document.elementFromPoint(a.right-1,a.top+9).outerHTML.slice(0,55)]}"""))
  print(p.evaluate("""()=>[...document.querySelectorAll('.scene-info *')].map(x=>[x.tagName,x.getBoundingClientRect().bottom,document.querySelector('main canvas').getBoundingClientRect().bottom])"""))
 b.close()
