from playwright.sync_api import sync_playwright
from pathlib import Path
import json,server,threading,tempfile,urllib.request
from http.server import ThreadingHTTPServer
url='http://127.0.0.1:48731'
with tempfile.TemporaryDirectory() as td:
 server.DB=Path(td)/'qa.db'
 srv=ThreadingHTTPServer(('127.0.0.1',0),server.Handler)
 srv.host='127.0.0.1:'+str(srv.server_port)
 base='http://'+srv.host
 srv.entries=server.discover()
 threading.Thread(target=srv.serve_forever,daemon=True).start()
 def saved():
  con=server.connect()
  result=con.execute('SELECT gallery,revision,payload FROM ballots').fetchall()
  con.close()
  return [(g,v,json.loads(x)['votes']) for g,v,x in result]
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  page=b.new_page(viewport=dict(width=1280,height=850))
  page.set_default_timeout(5000)
  errors=[]
  page.on('pageerror',lambda e:errors.append(str(e)[:100]))
  page.goto(url)
  print('live',page.title(),page.locator('main a').count(),flush=True)
  assert page.locator('main a').count()==len(srv.entries)
  page.locator('input').fill('Quire')
  page.locator('[href="/89/Review"]').click()
  assert page.locator('#submitVote').is_disabled()
  for w in (390,1280):
   page.set_viewport_size(dict(width=w,height=850))
   assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
  page.goto(base+'/89/Review')
  def click(selector):page.locator(selector).click()
  click('#design button:first-child')
  assert not saved()
  click('#submitVote')
  page.wait_for_function("document.querySelector('#submitVote').textContent.includes('Submitted')")
  g,v,x=saved()[0]
  assert v==1 and g=='89/Review' and len(x)==1 and x[0]['design']=='A' and x[0]['behavior']==None
  page.reload()
  assert page.locator('#submitVote').is_disabled()
  click('#show')
  click('#behavior button:last-child')
  page.select_option('#trial','1')
  click('#design button:nth-child(2)')
  page.keyboard.press('Control+Enter')
  page.wait_for_function("document.querySelector('#submitVote').textContent.includes('Submitted')")
  assert len(saved())==1
  g,v,x=saved()[0]
  assert v==2 and len(x)==2 and x[0]['behaviorAfterReveal'] and not x[0]['designAfterReveal'] and x[1]['design']=='B'
  page.route('**/submit/**',lambda r:r.abort())
  click('#design button:first-child')
  click('#submitVote')
  page.wait_for_function("document.querySelector('#submitVote').textContent.includes('Retry')")
  assert saved()[0][1]==2
  page.unroute('**/submit/**')
  click('#submitVote')
  page.wait_for_function("document.querySelector('#submitVote').textContent.includes('Submitted')")
  assert saved()[0][1]==3 and saved()[0][2][1]['design']=='A'
  page.on('dialog',lambda dialog:dialog.accept())
  click('#clear')
  page.wait_for_load_state()
  click('#behavior button:last-child')
  click('#submitVote')
  page.wait_for_function("document.querySelector('#submitVote').textContent.includes('Submitted')")
  assert len(saved())==2
  print('partial, update, persistence, flags, failure, retry and new ballot passed',errors,flush=True)
  assert not errors
  page.evaluate('localStorage.clear()')
  for k in srv.entries:
   page.goto(base+'/'+k,wait_until='domcontentloaded')
   assert page.locator('#submitVote').count()==1,k
   assert page.locator('#submitVote').is_disabled(),k
   assert not errors,(k,errors)
  print(len(srv.entries),'galleries loaded')
  b.close()
 srv.shutdown()
 srv.server_close()


