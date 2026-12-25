from pathlib import Path
from playwright.sync_api import sync_playwright
import json
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for page in ['Review','Revision']:
  for w in [1280,390]:
   p=b.new_page(viewport=dict(width=w,height=880))
   errors=[]
   p.on('pageerror',lambda e:errors.append(str(e)[:110]))
   p.set_default_timeout(6500)
   res=p.goto('http://127.0.0.1:48731/94/'+page)
   assert res.ok,res.status
   assert p.locator('#submitVote').is_disabled()
   for i in range(4):
    p.select_option('#trial',str(i))
    p.click('#design button:first-child')
    assert p.locator('#submitVote').is_enabled()
    p.click('summary')
    for j,side in enumerate('AB'):
     p.click('#solo'+side)
     f=p.locator('iframe').nth(j)
     c=f.content_frame.locator('canvas').first
     c.wait_for()
     p.wait_for_timeout(280)
     assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
     if w==1280 and i==0:
      f.evaluate("f=>{f.style.width='1280px';f.style.height='860px';f.style.position='fixed';f.style.left='0';f.style.top='0';f.style.zIndex='1000'}")
      p.wait_for_timeout(600)
      key=p.evaluate("j=>records[index].id.split('-').slice(0,2).join('-')+'-'+(sides[index]===j?'revised':records[index].id.split('-')[2])",j)
      pts=json.loads(Path('../research-'+('88' if 'revised' in key else '87')+'/points.json').read_text())[key]
      x,y=pts[:2]
      for mode in ['blur','capture']:
       p.locator('[data-arm='+mode+']').evaluate('b=>b.click()')
       p.wait_for_timeout(150)
       p.mouse.move(x,y)
       p.mouse.down()
       p.mouse.move(x,y+33,steps=8)
       p.mouse.up()
       p.wait_for_timeout(200)
       msg=p.locator('output').nth(j).inner_text()
       print(key,mode,msg,flush=True)
       assert msg in ['Focus loss simulated','Capture released','No capture to release']
      f.evaluate("f=>f.removeAttribute('style')")
    p.click('#both')
   assert all('createRadialGradient' in e for e in errors),errors
   print(page,w,len(errors),flush=True)
   p.close()
 b.close()
