"""Post-unmask exploratory challenges. Separate files, same 96 scripts and browser setup."""
import score,re,sys,json
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
def challenge(p,k,c):
 L=p.locator;E=p.evaluate;key=p.keyboard.press;wait=p.wait_for_timeout
 def ck(n,v):c.append([n,bool(v)])
 if k=='ledger':
  L('#list .delete-btn').nth(1).focus();key('Enter');wait(150)
  L('#text').fill('Bus');L('#amount').fill('-4');L('#form button').click();wait(160)
  u=p.get_by_role('button',name=re.compile(r'\b(undo|restore)\b',re.I)).first
  if u.count() and u.is_visible() and u.is_enabled():u.focus();key('Enter');wait(150)
  def check():
   return E('transactions.map(x=>[x.text,x.amount])')==[['Contract',180],['Paper',-25],['Taxi',-10],['Bus',-4]] and L('#balance').inner_text()=='$141.00'
  ck('Undo after adding another expense',check())
  p.reload(wait_until='load');wait(130);ck('Both changes retained after reload',check())
 if k=='signup':
  for i,v in zip(['username','email','password','password2'],['Alice','demo@example.org','example8','example8']):L('#'+i).fill(v)
  L('button[type=submit]').click();wait(100)
  L('#password').fill('changed9');key('Tab');wait(550)
  ck('Change password reflags confirmation before submit',E("password2.parentElement.classList.contains('error')&&password2.getAttribute('aria-invalid')==='true'"))
  L('#password2').fill('changed9');key('Tab');wait(550)
  L('#username').fill('   ');L('button[type=submit]').click();wait(200)
  ck('Reject whitespace username with matching new passwords',E("username.parentElement.classList.contains('error')&&password2.parentElement.classList.contains('success')"))
 if k=='rank':
  slots=L('#draggable-list li')
  def btn(i):return slots.nth(i).get_by_role('button',name=re.compile(r'\b(up|earlier|higher|previous)\b|[↑▲⬆▴]',re.I)).first
  slots.first.locator('.draggable').drag_to(slots.nth(2).locator('.number'));wait(150)
  before=L('.person-name').all_text_contents()
  button=btn(2)
  if button.count() and button.is_enabled():button.focus();key('Enter');wait(160)
  expected=[before[0],before[2],before[1],*before[3:]]
  moved=L('.person-name').all_text_contents()==expected
  ck('Move formerly first item up after dragging it down',moved)
  key('Enter');wait(160)
  ck('Repeat Enter on same item without refocusing',moved and L('.person-name').all_text_contents()==[before[2],before[0],before[1],*before[3:]])
 if k=='player':
  L('#video').focus();p.keyboard.down('Space');wait(120);p.keyboard.down('Space');wait(100);p.keyboard.up('Space');wait(250)
  ck('Held Space starts once',E('!video.paused&&window.playCount===1'))
  E('()=>{video.pause();video.currentTime=video.duration-0.25}')
  wait(150);L('#play').click();wait(850)
  ck('End of clip resets play label',E('video.ended') and p.get_by_role('button',name=re.compile(r'\b(play|replay|resume|start)\b',re.I)).and_(L('#play')).count())
from score import folders,serve,rows,hashlib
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

  challenge(p,k,checks)
  assert len(checks)==2
  return dict(id=uid,checks=dict(checks),errors=errors,sha=hashlib.sha256(code).hexdigest(),browser=b.version)
 finally:ctx.close()

def run(ids):
 with score.sync_playwright() as pw:
  b=pw.chromium.launch(channel='chrome')
  for uid in ids:
   try:
    d=single(b,uid)

    assert len(d['checks'])==2
    (folder/(uid+'.json')).write_text(json.dumps(d,indent=2))
   except Exception as ex:print(uid,str(ex)[:170],flush=True)
  b.close()
if __name__=='__main__':

 folder=Path('corrected');folder.mkdir(exist_ok=True)
 ids=sorted(p.stem for p in Path('runs').glob('player*.js') if not (folder/(p.stem+'.json')).exists())
 with ThreadPoolExecutor(4) as pool:list(pool.map(run,[ids[i::4] for i in range(4)]))



