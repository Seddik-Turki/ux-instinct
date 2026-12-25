from workflow import *
def run(tab,n,r):
 p=tab()
 p.context.add_init_script("Object.defineProperty(navigator,'onLine',{get:()=>true})")
 p.reload(timeout=18000)
 p.wait_for_timeout(860)
 act(p,n,'home')
 token='Silica 618'
 def snap(k):
  text=value(field(p,n,'chat'))
  log=loc(p,n,'log')
  status=log.evaluate("""(e,m)=>{
   const all=[e,...e.querySelectorAll('*')].filter(a=>a.innerText?.includes(m));
   let a=all.at(-1);
   if(!a)return [];
   const hits=[];
   for(let i=0;i<4&&a&&a!==e;i++,a=a.parentElement){
    const bits=Array.from(a.querySelectorAll('[title],[aria-label],[data-status],time')).slice(-6).map(x=>x.title||x.getAttribute('aria-label')||x.dataset.status||x.innerText);
    hits.push([a.innerText?.slice(0,110),String(a.className).slice(0,35),bits])
   }
   return hits
  }""",token)
  r[k]=dict(status=status,count=log.inner_text().count(token),draft=text,toggle=mode(p,n))
  p.screenshot(path=out/(n+'.'+k+'.jpg'),quality=80)
 def send():
  if 'send' in cfg[n]:act(p,n,'send')
  else:p.keyboard.press('Enter')
  p.wait_for_timeout(540)
 act(p,n,'toggle')
 write(p,field(p,n,'chat'),token)
 send()
 snap('enqueued')
 write(p,field(p,n,'chat'),'Agate 236')
 for i in range(2):
  if i:act(p,n,'toggle')
  act(p,n,'toggle')
  p.wait_for_timeout(2700)
  snap('reconnect'+str(i+1))
 p.close(run_before_unload=False);p=tab();p.wait_for_timeout(900)
 act(p,n,'home')
 snap('checkReload')
 r['single']=all(r[k]['count']==1 for k in ['enqueued','reconnect1','reconnect2','checkReload'])
 r['kept']=all(r[k]['draft']=='Agate 236' for k in ['reconnect1','reconnect2','checkReload'])
 t=field(p,n,'chat')
 t.fill(token)
 p.wait_for_timeout(570)
 send()
 p.wait_for_timeout(1700)
 snap('repeatMessage')
 r['repeat']=r['single'] and r['repeatMessage']['count']==2 and r['repeatMessage']['draft']==''
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for n in cfg:
  if sys.argv[1:] and n not in sys.argv[1:]:continue
  f=out/(n+'.html')
  dest=f.with_suffix('.delivery')
  if dest.exists():continue
  with application(b,f,1280) as (tab,errors):
   r=dict(source=matches(f)['output'],errors=errors)
   try:run(tab,n,r)
   except Exception as e:r['issue']=str(e)[:200] or type(e).__name__
   dest.write_text(json.dumps(r))
   print(n,r.get('single'),r.get('kept'),r.get('repeat'),r.get('issue'),errors,flush=True)
 b.close()
