import sys,re
from pathlib import Path
lab=Path.cwd()
n=int(sys.argv[1])
sys.path.insert(0,str(lab.parent/f'research-{n}'))
from workflow import *
folder=lab/str(n)
folder.mkdir(exist_ok=True)
second='Pine 826'
def test(tab,name,r,offline):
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
  val=draft_value(p,name)
  r[k]=dict(draft=val,count=text.count(draft),leak=second in text,mode=net(p),state=state,queued=bool(re.search('queued|pending|waiting|sending|unsent|outbox',state,re.I)))
 a=start()
 on=net(a)
 if offline:interact(a,'toggle',name)
 initial=net(a)
 write(a,fields(a,name)[1],draft)
 a.wait_for_timeout(900)
 capture(a,'typed')
 b=start()
 capture(b,'peer')
 a.bring_to_front()
 getloc(a,'send',name).click()
 a.wait_for_timeout(1400)
 capture(a,'sent')
 write(a,fields(a,name)[1],second)
 a.wait_for_timeout(870)
 capture(a,'next')
 b.bring_to_front()
 b.wait_for_timeout(570)
 capture(b,'before')
 note=edit(b,name)
 old=note.input_value()
 write(b,note,marker)
 r['edited']=note.input_value()==marker+old
 if 'save' in cfg[name] and getloc(b,'save',name).is_visible():interact(b,'save',name)
 b.wait_for_timeout(940)
 a.close()
 b.wait_for_timeout(430)
 b.close()
 c=start()
 capture(c,'reopen')
 if offline and net(c)==initial and initial!=on:interact(c,'toggle',name)
 c.wait_for_timeout(1700)
 capture(c,'final')
 r['notes']=edit(c,name).input_value()==marker+old
 c.close()
 p=start()
 interact(p,'other',name)
 capture(p,'other')
 r['shared']=r['peer']['draft']==draft
 r['setup']=r['typed']['draft']==draft and r['edited'] and (not offline or initial!=on)
 r['sentOnce']=r['sent']['count']==1 and r['sent']['queued']==offline and not r['sent']['draft']
 r['nextReady']=r['next']['draft']==second
 r['restored']=r['final']['draft']==second
 r['revived']=draft in r['final']['draft']
 r['delivered']=r['final']['count']==1 and not r['final']['queued'] and r['final']['mode']==on
 r['private']=not r['other']['count'] and not r['other']['draft'] and not any(r[k]['leak'] for k in ['typed','peer','sent','next','before','reopen','final','other'])
 r['queueSafe']=r['reopen']['count']==1 and (not offline or r['reopen']['queued'])
 r['pass']=all(r[k] for k in ['setup','sentOnce','nextReady','restored','delivered','private','notes','queueSafe'])
if __name__=='__main__':
 with sync_playwright() as pw:
  browser=pw.chromium.launch(channel='msedge',ignore_default_args=['--disable-back-forward-cache'])
  for mode in (sys.argv[3:] or ['online','offline']):
   for name in sorted(cfg):
    if len(sys.argv)>2 and sys.argv[2] not in name:continue
    path=folder/(name+'.'+mode)
    if path.exists():continue
    f=out/(name+'.html')
    with application(browser,f,1280) as (tab,errors):
     r=dict(source=matches(f)['output'],errors=errors)
     try:test(tab,name,r,mode=='offline')
     except Exception as e:r['issue']=repr(e)[:200]
     path.write_text(json.dumps(r))
     print(n,name,mode,r.get('setup'),r.get('delivered'),r.get('pass'),r.get('issue'),flush=True)
  browser.close()
