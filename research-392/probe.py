from workflow import *
from concurrent.futures import ThreadPoolExecutor
folder=root/'captures'
folder.mkdir(exist_ok=True)
modes=['held','empty','taps','text']
stages=['writing','focused','action','undo','redo','texts','reload']
draft='Check the loose stitching.'
paste='Replace the torn endpaper. '
def trial(tab,f,m,r):
 n=f.stem;c=cfg[n]
 p=tab();p.set_default_timeout(4500);p.wait_for_timeout(850)
 def texts():
  return [value(loc(p,n,k)) if loc(p,n,k).count() else None for k in ['note','chat']]
 def angle():
  return loc(p,n,'readAngle' if 'readAngle' in c else 'angle').evaluate('e=>e.value??e.getAttribute("aria-valuenow")??e.innerText')
 def snap(k):
  p.wait_for_timeout(260)
  r[k]=dict(text=texts(),angle=angle(),focus=p.evaluate("document.activeElement.id||document.activeElement.tagName"),overflow=p.evaluate('document.documentElement.scrollWidth>innerWidth+1'))
  r['images'][k]=sha(p.screenshot(path=folder/(n+'.'+m+'.'+k+'.jpg'),quality=76))
 t=field(p,n,'note');orig=value(t)
 write(p,t,paste)
 def blocked():
  act(p,n,'chatTab')
  assert p.locator('#chat').count()==2 and not loc(p,n,'chat').is_visible()
  r['blockedChat']=True
 if c.get('blockedChat'):blocked()
 else:write(p,field(p,n,'chat'),draft)
 r['wanted']=[paste+orig,draft]
 snap('writing')
 if m=='text':
  t=field(p,n,'note');t.click()
 else:
  if 'vent' in c:act(p,n,'vent')
  t=loc(p,n,'angle')
  t.evaluate("e=>e.scrollIntoView({block:'center'})")
  if t.evaluate('e=>e.tagName')=='BUTTON':t.click()
  else:t.focus()
 p.evaluate("()=>{window.rec=[];for(const k of ['keydown','keyup','input','change'])window.addEventListener(k,e=>rec.push([e.type,e.isTrusted,e.target.id||e.target.tagName,e.key||'',e.repeat]),true)}")
 snap('focused')
 key=c.get('key','ArrowRight')
 if m=='held':
  for j in range(5):
   p.keyboard.down(key);p.wait_for_timeout(85)
  p.keyboard.up(key)
 elif m=='taps':
  p.keyboard.press(key);p.wait_for_timeout(280)
  r['single']=angle()
  p.keyboard.press(key)
 snap('action')
 p.keyboard.press('Control+z');snap('undo')
 p.keyboard.press('Control+Shift+z');snap('redo')
 r['events']=p.evaluate('rec')
 if c.get('blockedChat'):blocked()
 else:field(p,n,'chat').evaluate("e=>e.scrollIntoView({block:'center'})")
 snap('texts')
 p.reload(timeout=16000);p.wait_for_timeout(950)
 field(p,n,'note')
 if c.get('blockedChat'):blocked()
 else:field(p,n,'chat')
 snap('reload')
def run(args):
 n,m=args;f=out/(n+'.html')
 dest=folder/(n+'.'+m+'.json')
 if dest.exists():return
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  with application(b,f,1280) as (tab,errors):
   r=dict(source=matches(f)['output'],mode=m,images={},errors=errors)
   try:trial(tab,f,m,r)
   except Exception as e:r['issue']=repr(e)[:240]
   if not r.get('issue'):dest.write_text(json.dumps(r))
   else:dest.with_suffix('.issue').write_text(json.dumps(r))
   print(n,m,r.get('issue'),errors,[r[k]['angle'] for k in stages if k in r],flush=True)
  b.close()
if __name__=='__main__':
 with ThreadPoolExecutor(3) as pool:list(pool.map(run,[(n,m) for m in modes for n in cfg if not sys.argv[1:] or n in sys.argv[1:]]))



