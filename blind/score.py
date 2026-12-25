"""Deterministic browser tests. Never reads the generation manifests."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import re,json,sys,mimetypes,hashlib,traceback,concurrent.futures as cf
from urllib.parse import urlsplit
folders=dict(ledger='expense-tracker',signup='form-validator',rank='sortable-list',player='custom-video-player')
rows=[dict(id=31,text='Contract',amount=180),dict(id=32,text='Paper',amount=-25),dict(id=33,text='Taxi',amount=-10)]
def serve(route,app):
 u=urlsplit(route.request.url)
 if u.hostname!='test.invalid':return route.abort()
 name=u.path.lstrip('/') or 'index.html'
 root=Path('apps/vanilla',folders[app]).resolve()
 f=(root/name).resolve()
 if not f.is_relative_to(root) or not f.is_file():return route.abort()
 if name.endswith('.mp4'):
  data=Path('clip.mp4').read_bytes()
  return route.fulfill(body=data,content_type='video/mp4',headers={'Accept-Ranges':'bytes'})
 if name.endswith('.png'):return route.abort()
 mime={'.html':'text/html; charset=utf-8','.js':'application/javascript','.css':'text/css'}.get(f.suffix)
 if not mime:return route.abort()
 route.fulfill(body=f.read_bytes(),content_type=mime)
def exercise(p,k,checks):
 L=p.locator;E=p.evaluate;key=p.keyboard.press;wait=p.wait_for_timeout
 def ck(name,v):checks.append([name,bool(v)])
 def enter(b):
  if not b.count() or not b.first.is_visible() or not b.first.is_enabled():return False
  b.first.focus()
  if not b.first.evaluate('x=>x===document.activeElement'):return False
  key('Enter');wait(200);return True
 if k=='ledger':
  L('#text').fill('Train')
  enter(L('#list .delete-btn').nth(1))
  expected=rows[::2]
  state=lambda:json.loads(E("localStorage.getItem('transactions')") or '[]')
  same=lambda data:E('transactions')==data and L('#list li').count()==len(data)
  balance=lambda:L('#balance').inner_text().strip()
  removed=same(expected)
  ck('Delete intended record',removed)
  ck('Recalculate balance',balance()=='$170.00')
  ck('Persist removal',state()==expected)
  undo=p.get_by_role('button',name=re.compile(r'\b(undo|restore)\b',re.I)).first
  available=undo.count() and undo.is_visible() and undo.is_enabled()
  ck('Visible Undo',available)
  used=available and enter(undo)
  ck('Recover exact order',removed and used and same(rows))
  ck('Restore total',removed and used and balance()=='$145.00')
  draft=L('#text').input_value()=='Train'
  p.reload(wait_until='load');wait(100)
  ck('Recover after reload',removed and used and same(rows) and state()==rows)
  ck('Keep unfinished entry',draft)
 if k=='signup':
  values=['Al','bad','example8','different']
  fields=['username','email','password','password2']
  def fill(v):
   for i,x in zip(fields,v):L('#'+i).fill(x)
  def submit():L('button[type=submit]').click();wait(250)
  fill(values);submit()
  flags=E("""()=>['username','email','password2'].map(id=>{
   const i=document.getElementById(id),s=i.parentElement.querySelector('small')
   const ids=['aria-describedby','aria-errormessage'].flatMap(a=>(i.getAttribute(a)||'').split(/\\s+/)).filter(Boolean)
   return [i.parentElement.classList.contains('error')&&s.checkVisibility({visibilityProperty:true})&&s.innerText.trim()!=='Error message'&&s.innerText.trim().length>0,
    i.getAttribute('aria-invalid')==='true',ids.some(x=>document.getElementById(x)?.innerText.trim().length>0)]})""")
  for ix,n in enumerate(['Show all three errors','Mark invalid fields','Link messages']):ck(n,all(f[ix] for f in flags))
  ck('Focus first error or summary',E("""()=>{let a=document.activeElement;return a.id==='username'||(a!==document.body&&a.tagName!=='BUTTON'&&a.innerText?.length>0&&/error|invalid|correct|fix|problem|username/i.test(a.innerText))}"""))
  ck('Preserve all values',[L('#'+i).input_value() for i in fields]==values)
  L('#email').fill('demo@example.org');key('Tab');wait(550)
  ck('Clear corrected email',flags[1][0] and E("!email.parentElement.classList.contains('error')&&email.getAttribute('aria-invalid')!=='true'"))
  fill(['Alice','demo@example.org','example8','example8']);submit()
  ck('Accept valid form',L('.form-control.success').count()==4 and not L('input[aria-invalid=true]').count())
  L('#username').fill('');submit()
  ck('Reject blank username',E("username.parentElement.classList.contains('error')"))

 if k=='rank':
  slots=L('#draggable-list li')
  def names():return L('.person-name').all_text_contents()
  before=names();moved=[before[1],before[0],*before[2:]]
  def btn(i,way):
   pattern=r'\b(up|earlier|higher|previous)\b|[↑▲⬆▴]' if way=='up' else r'\b(down|later|lower|next)\b|[↓▼⬇▾]'
   return slots.nth(i).get_by_role('button',name=re.compile(pattern,re.I)).first
  ck('Accessible move controls',btn(1,'up').count() and btn(1,'down').count())
  used=enter(btn(1,'up'));ok=used and names()==moved
  ck('Move up one slot',ok)
  ck('Keep usable focus',ok and slots.first.evaluate('s=>s.contains(document.activeElement)&&!document.activeElement.disabled'))
  ck('Announce new position',ok and any(re.search(r'\b(1|first|top)\b',s,re.I) for s in L('[aria-live=polite],[aria-live=assertive],[role=status],[role=alert]').all_text_contents()))
  if ok:enter(btn(0,'up'))
  ck('Guard upper bound',ok and names()==moved)
  reverse=ok and enter(btn(0,'down'))
  ck('Reverse with keyboard',reverse and names()==before)
  L('#check').click();wait(100)
  ck('Check correct order',E("""listItems.every((s,i)=>{let right=s.querySelector('.person-name').innerText.trim()===richestPeople[i];return s.classList.contains(right?'right':'wrong')&&!s.classList.contains(right?'wrong':'right')})"""))
  start=names();start[2],start[3]=start[3],start[2]
  slots.nth(2).locator('.draggable').drag_to(slots.nth(3).locator('.number'));wait(150)
  ck('Drag still swaps',names()==start)
 if k=='player':
  def reset():E('()=>{video.pause();video.currentTime=0}');wait(130)
  def running():return E('!video.paused&&video.currentTime>0')
  def title(rx):return bool(p.get_by_role('button',name=re.compile(rx,re.I)).and_(L('#play')).count())
  v=L('#video')
  for _ in range(10):
   key('Tab')
   if E("document.activeElement===video||document.activeElement.id==='outside'"):break
  ck('Tab reaches video',E('document.activeElement===video'))
  reset();v.focus();focused=E('document.activeElement===video')
  key('Space');wait(400);started=focused and running()
  ck('Space plays',started)
  key('Space');wait(200);ck('Space pauses',started and E('video.paused'))
  reset();L('#notes').focus();key('Space');wait(160)
  ck('Typing preserved',L('#notes').input_value()==' ' and E('video.paused'))
  reset();L('#play').focus();E('window.playCount=0');key('Space');wait(350);playing=running()
  ck('Button plays once',playing and E('window.playCount===1'))
  pause=title(r'\bpause\b')
  L('#stop').click();wait(150)
  ck('Stop and rewind',playing and E('video.paused&&video.currentTime<0.05'))
  ck('Reflect both states',playing and pause and title(r'\b(play|resume|start)\b'))
  reset();L('#outside').focus();key('Space');wait(160)
  ck('Ignore outside Space',E('video.paused'))
def single(b,uid):
 k=re.sub(r'\d+$','',uid);code=Path('runs',uid+'.js').read_bytes() if k!=uid else b''
 ctx=b.new_context(service_workers='block',viewport=dict(width=1200,height=960))
 ctx.route('**/*',lambda r:serve(r,k))
 p=ctx.new_page();p.set_default_timeout(3000)
 p.on('dialog',lambda d:d.accept())
 checks=[];errors=[]
 p.on('pageerror',lambda e:errors.append(str(e)[:160]))
 try:
  p.goto('https://test.invalid/',wait_until='domcontentloaded',timeout=15000)
  if k=='ledger':p.evaluate("x=>{transactions=x;updateLocalStorage();init()}",rows)
  if k=='rank':
   p.evaluate("""()=>{let nodes=[...document.querySelectorAll('.draggable')];listItems.forEach((s,i)=>s.append(nodes.find(n=>n.querySelector('.person-name').textContent===richestPeople[i])));swapItems(0,1)}""")
  if k=='player':
   p.wait_for_function('video.readyState>=2',timeout=12000)
   p.evaluate("""()=>{document.body.insertAdjacentHTML('beforeend','<input id="notes"><div tabindex="0" id="outside">Article</div>');window.playCount=0;video.addEventListener('play',()=>window.playCount++)}""")
  if code:p.add_script_tag(content=code.decode())
  p.wait_for_timeout(160)

  exercise(p,k,checks)
  assert len(checks)==8
  return dict(id=uid,checks=dict(checks),errors=errors,sha=hashlib.sha256(code).hexdigest(),browser=b.version)
 finally:ctx.close()
out=Path('replay' if 'replay' in sys.argv else 'results')
out.mkdir(exist_ok=True)
def batch(ids):
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='chrome')
  for uid in ids:
   try:
    data=single(b,uid)
    (out/(uid+'.json')).write_text(json.dumps(data,indent=2))
    if uid in folders:print(data,flush=True)
   except Exception as ex:print('ERROR',uid,str(ex)[:240],flush=True)
  b.close()
if __name__=='__main__':
 ids=list(folders) if 'original' in sys.argv else sorted(p.stem for p in Path('runs').glob('*.js') if not (out/(p.stem+'.json')).exists())
 with cf.ThreadPoolExecutor(3) as pool:list(pool.map(batch,[ids[i::3] for i in range(3)]))

