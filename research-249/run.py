import sys,re
from pathlib import Path
lab=Path.cwd()
n=int(sys.argv[1])
sys.path.insert(0,str(lab.parent/f'research-{n}'))
from workflow import *
folder=lab/str(n)
folder.mkdir(exist_ok=True)
second='Pine 826'
steps=['queued','old','typed','ack','resumed','survivor','reopen','other']
def test(tab,name,r,frozen):
 def start():
  p=tab()
  p.set_default_timeout(7200)
  p.wait_for_timeout(900)
  interact(p,'home',name)
  return p
 def net(p):
  return getloc(p,'toggle',name).evaluate("e=>[e.innerText,e.title,e.getAttribute('aria-label'),e.getAttribute('aria-checked'),e.getAttribute('aria-pressed'),e.matches('input')?e.checked:e.querySelector('input')?.checked]")
 def capture(p,k):
  log=getloc(p,'log',name)
  text=log.inner_text()
  state=log.evaluate("""(e,needle)=>{
   let item=e;
   while([...item.children].some(x=>x.textContent.includes(needle)))item=[...item.children].find(x=>x.textContent.includes(needle));
   if(item!==e&&item.parentElement!==e)item=item.parentElement;
   if(item!==e&&item.parentElement!==e&&!/queued|pending|sent|waiting/i.test(item.innerText))item=item.parentElement;
   return item.innerText.slice(-120)
  }""",draft)
  # Edge may resume the document without reattaching its child frame in Playwright.
  if k=='resumed' and frozen and cfg[name]['chat'].startswith('frame:') and r.get('events'):
   sel=cfg[name]['chat'][6:]
   val=p.evaluate("""s=>{const f=[...document.querySelectorAll(s)].find(f=>f.getClientRects().length);return f?.contentDocument?.querySelector('textarea,input:not([type=hidden])')?.value}""",sel)
   if val is None:val=draft_value(p,name)
  else:val=draft_value(p,name)
  r[k]=dict(draft=val,count=text.count(draft),leak=second in text,mode=net(p),state=state,queued=bool(re.search('queued|pending|waiting|sending|unsent|outbox',state,re.I)))
 a=start()
 a.evaluate("""()=>{window.life=[];for(let k of ['freeze','resume','visibilitychange'])document.addEventListener(k,e=>life.push([e.type,e.isTrusted,document.visibilityState]))}""")
 on=r['on']=net(a)
 interact(a,'toggle',name)
 off=r['off']=net(a)
 assert on!=off
 write(a,fields(a,name)[1],draft)
 getloc(a,'send',name).click()
 a.wait_for_timeout(550)
 capture(a,'queued')
 b=start()
 assert a.context==b.context
 capture(b,'old')
 a.bring_to_front()
 write(a,fields(a,name)[1],second)
 a.wait_for_timeout(610)
 capture(a,'typed')
 b.bring_to_front()
 if frozen:
  cd=a.context.new_cdp_session(a)
  r['reasons']=[]
  cd.on('Page.backForwardCacheNotUsed',lambda event:r['reasons'].extend(x.get('reason') for x in event.get('notRestoredExplanations',[])))
  cd.send('Page.enable')
  away='https://trial.invalid/away'
  a.context.route(away,lambda route:route.fulfill(body='<title>Interruption</title>',content_type='text/html'))
  a.goto(away,timeout=18000)
  b.bring_to_front()
  b.wait_for_timeout(460)
 try:
  r['toggled']=net(b)==off
  if r['toggled']:interact(b,'toggle',name)
  b.wait_for_timeout(1650)
  capture(b,'ack')
 finally:
  if frozen:a.go_back(wait_until='commit',timeout=18000)
 a.bring_to_front()
 a.wait_for_timeout(950)
 r['events']=a.evaluate('window.life||[]')
 if frozen and not r['events']:
  r['reloadReasons']=a.evaluate("performance.getEntriesByType('navigation')[0]?.notRestoredReasons?.reasons?.map(r=>r.reason)??[]")
  interact(a,'home',name)
 capture(a,'resumed')
 a.close()
 b.bring_to_front()
 b.wait_for_timeout(540)
 capture(b,'survivor')
 b.close()
 p=start()
 capture(p,'reopen')
 interact(p,'other',name)
 capture(p,'other')
 r['verified']=not frozen or [k for k,trusted,_ in r['events'] if k in ['freeze','resume'] and trusted]==['freeze','resume']
 r['initial']=r['queued']['count']==r['old']['count']==1 and r['typed']['draft']==second and r['old']['mode']==off
 r['transition']=r['toggled'] and r['old']['queued'] and not r['ack']['queued'] and r['ack']['count']==1 and r['ack']['mode']==on
 r['private']=not any(r[k]['leak'] for k in steps) and r['other']['count']==0 and not r['other']['draft']
 r['draftBack']=r['reopen']['draft']==second
 r['online']=r['reopen']['count']==1 and not r['reopen']['queued'] and r['reopen']['mode']==on
 r['live']=r['resumed']['draft']==second and r['resumed']['count']==1 and r['resumed']['mode']==on and not r['resumed']['queued']
 r['pass']=all(r[k] for k in ['verified','initial','transition','private','draftBack','online'])
if __name__=='__main__':
 with sync_playwright() as pw:
  browser=pw.chromium.launch(channel='msedge',ignore_default_args=['--disable-back-forward-cache'])
  for mode in (sys.argv[3:] or ['back','awake','awake2','back2']):
   for name in sorted(cfg):
    if len(sys.argv)>2 and sys.argv[2] not in name:continue
    path=folder/(name+'.'+mode)
    if path.exists():continue
    f=out/(name+'.html')
    with application(browser,f,1280) as (tab,errors):
     r=dict(source=matches(f)['output'],errors=errors)
     try:test(tab,name,r,mode.startswith('back'))
     except Exception as e:r['issue']=repr(e)[:200]
     path.write_text(json.dumps(r))
     print(n,name,mode,r.get('verified'),r.get('transition'),r.get('pass'),r.get('issue'),flush=True)
  browser.close()
