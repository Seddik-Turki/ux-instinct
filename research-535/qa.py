import sys
sys.path.insert(0,'../research-530')
from ballot import *
from playwright.sync_api import sync_playwright
import threading,tempfile,types,hashlib
from http.server import ThreadingHTTPServer
hub=root.parent/'review-hub'
def serve(td,old=False):
 s=types.ModuleType('stage')
 s.__file__=str(hub/'server.py')
 exec(compile(((root.parent/'research-525/server.v2') if old else hub/'server.py').read_bytes(),s.__file__,'exec'),s.__dict__)
 s.DB=td/'qa.db'
 s.HOME=Path.cwd()
 html,records=fixture()
 file=td/'Review.html'
 file.write_bytes(html.encode())
 server=ThreadingHTTPServer(('127.0.0.1',0),s.Handler)
 server.entries={'530/Review':(file,records,hashlib.sha256(html.encode()).hexdigest())}
 server.host='127.0.0.1:'+str(server.server_port)
 threading.Thread(target=server.serve_forever,daemon=True).start()
 return server,s
def readrows(s):
 from contextlib import closing
 with closing(s.connect()) as con:return [(rev,json.loads(payload)['votes']) for rev,payload in con.execute('SELECT revision,payload FROM ballots')]
def check(b,w):
 with tempfile.TemporaryDirectory() as td:
  server,s=serve(Path(td))
  p=b.new_page(viewport=dict(width=w,height=940))
  p.set_default_timeout(9500)
  errors=[];p.on('pageerror',lambda e:errors.append(str(e)[:200]))
  assert p.goto('http://'+server.host+'/530/Review').ok
  assert not errors,errors
  def choose(name):p.get_by_role('button',name=name,exact=True).click()
  def save():
   p.keyboard.press('Control+Enter')
   p.wait_for_function("document.querySelector('#submitVote').textContent.includes('Submitted')")
  def fit():assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
  fit();assert not p.locator('#taskPanel').is_visible()
  choose('Design A');p.click('#openLive');fit()
  assert not p.locator('#startHints').is_visible()
  choose('Interaction Tie');save()
  info=p.locator('#submitInfo')
  assert 'Votes saved · First pass 0/2' in info.inner_text() and 'Mark A and B' in info.inner_text(),info.inner_text()
  assert p.locator('#show').is_disabled()
  p.reload()
  assert 'Try live apps' in info.inner_text(),info.inner_text()
  p.click('#openLive');choose('A Done');save()
  assert 'Mark B' in info.inner_text() and 'First pass 0/2' in info.inner_text()
  fit()
  assert readrows(s)[0][1][0]['task']==dict(first=['done',None],prompted=[None,None],hint=False)
  p.reload();p.click('#openLive')
  assert p.locator('[aria-label="A Done"]').get_attribute('aria-pressed')=='true'
  choose('B Stuck');choose('Interaction Tie')
  assert p.locator('#show').is_disabled() and not p.locator('#startHints').is_visible()
  def ready():
   fr=p.locator('#panels iframe').first.element_handle().content_frame()
   fr.wait_for_function('document.body && document.body.innerText.trim().length>20',timeout=80000)
   p.wait_for_timeout(350)
  ready()
  p.screenshot(path=f'first-{w}.jpg',quality=88)
  p.click('#next')
  assert p.locator('#trial').input_value()=='1'
  assert 'First pass 1/2' in info.inner_text()
  choose('Design B');p.click('#openLive');choose('A Skip');choose('B Done');choose('Interaction B')
  assert p.locator('#startHints').is_visible()
  p.click('#startHints');fit()
  assert 'arrow key' in p.locator('#question').inner_text() and p.locator('#behavior button:disabled').count()==3
  choose('A Stuck');choose('B Done')
  assert p.locator('#show').is_disabled()
  p.click('#next');p.click('#openLive')
  assert p.locator('#taskAnswers button:disabled').count()==6
  p.click('#startHints');choose('A Done');choose('B Skip')
  assert not p.locator('#show').is_disabled()
  assert 'With instructions 2/2' in info.inner_text()
  ready()
  p.screenshot(path=f'second-{w}.jpg',quality=88)
  with p.expect_download() as d:p.click('#export')
  csv=Path(d.value.path()).read_text()
  assert 'masked-qa' not in csv and 'done,stuck,true,done,skip' in csv
  p.route('**/submit/**',lambda r:r.abort())
  p.click('#submitVote');p.wait_for_function("document.querySelector('#submitVote').textContent.includes('Retry')")
  assert readrows(s)[0][0]==2
  p.unroute('**/submit/**');save()
  rev,votes=readrows(s)[0]
  assert rev==3 and len(votes)==2 and votes[1]['task']['first']==['skip','done'] and votes[1]['task']['prompted']==['stuck','done']
  p.click('#show');assert 'masked-qa' in p.locator('#result').inner_text()
  assert p.locator('#taskAnswers button:disabled').count()==6
  save()
  assert readrows(s)[0][1][0]['revealed']
  assert not errors,errors
  p.close();server.shutdown();server.server_close()
  print(w,'PASS',flush=True)
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for w in [1280,390]:check(b,w)
 with tempfile.TemporaryDirectory() as td:
  server,s=serve(Path(td),True)
  p=b.new_page();p.goto('http://'+server.host+'/530/Review')
  assert not p.locator('#submitVote').count() and 'Restart' in p.locator('aside [role=alert]').inner_text()
  p.close();server.shutdown();server.server_close()
  print('legacy guard passed')
 b.close()



