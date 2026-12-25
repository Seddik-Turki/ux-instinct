import sys
sys.path.insert(0,'../review-hub')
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
 srv.entries=server.discover(522)
 threading.Thread(target=srv.serve_forever,daemon=True).start()
 def saved():
  con=server.connect()
  result=con.execute('SELECT gallery,revision,payload FROM ballots').fetchall()
  con.close()
  return [(g,v,json.loads(x)['votes']) for g,v,x in result]
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  page=b.new_page(viewport=dict(width=1280,height=850))
  page.set_default_timeout(12000)
  errors=[]
  page.on('pageerror',lambda e:errors.append(str(e)[:100]))
  page.goto(base+'/522/Review')
  p=page
  def rate(label):p.get_by_role('button',name=label,exact=True).click()
  def submit():
   p.click('#submitVote')
   p.wait_for_function("document.querySelector('#submitVote').textContent.includes('Submitted')")
  assert not p.locator('#show').is_visible()
  rate('Design A');rate('Design B');submit()
  assert saved()[0][2][0]['design']=='B'
  p.click('#openLive')
  assert p.locator('#show').is_disabled()
  p.reload()
  assert p.locator('#design button:disabled').count()==3
  p.click('#openLive')
  rate('Interaction Tie')
  p.click('#show')
  rate('Interaction A')
  submit()
  vote=saved()[0][2][0]
  assert vote['design']=='B' and not vote['designAfterReveal'] and vote['behaviorAfterReveal']
  p.select_option('#trial','1')
  assert p.locator('#openLive').is_disabled() and not p.locator('#result').inner_text()
  rate('Design Tie')
  with p.expect_download() as e:p.click('#export')
  csv=Path(e.value.path()).read_text()
  assert all('gpt-' not in line for line in csv.splitlines()[2:])
  p.route('**/submit/**',lambda r:r.abort());p.click('#submitVote')
  p.wait_for_function("document.querySelector('#submitVote').textContent.includes('Retry')")
  assert saved()[0][1]==2
  p.unroute('**/submit/**');submit()
  assert saved()[0][1]==3 and saved()[0][2][1]['design']=='Tie'
  p.on('dialog',lambda d:d.accept())
  p.click('#clear');p.wait_for_load_state()
  p.wait_for_selector('#design button:enabled')
  assert p.locator('#openLive').is_disabled()
  rate('Design A');submit()
  assert len(saved())==2 and not errors,errors
  print('First-impression lock, refresh, reveal, CSV masking, partial submission, retry and second ballot passed.')
  b.close()

