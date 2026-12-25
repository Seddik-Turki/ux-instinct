from workflow import *
def repeat(tab,n,r):
 a=start(tab,n)
 on=networkflag(mode(a,n))
 act(a,n,'toggle')
 assert networkflag(mode(a,n))!=on
 token='Confirm 643'
 later='Reply 278'
 def snap(key):
  text=loc(a,n,'log').inner_text()
  t=field(a,n,'chat')
  d=r[key]=dict(visible=text.count(token),leak=later in text,value=value(t),focused=t.evaluate('e=>e.ownerDocument.activeElement===e'))
  return d
 for i in [1,2]:
  t=field(a,n,'chat')
  t.fill(token)
  a.wait_for_timeout(670)
  if not loc(a,n,'send').is_enabled():
   r['blocked']=i
   break
  act(a,n,'send')
  a.wait_for_timeout(570)
  snap('send'+str(i))
 field(a,n,'chat').fill(later)
 a.wait_for_timeout(800)
 snap('draft')
 for k in ['online','again','twice']:
  act(a,n,'toggle')
  a.wait_for_timeout(930)
  snap(k)
 assert networkflag(mode(a,n))==on
 a.close()
 a=start(tab,n)
 snap('fresh')
 r['distinct']=all(r[k]['visible']==2 for k in ['online','twice','fresh'])
 r['clean']=all(r[k]['value']==later and not r[k]['leak'] for k in ['draft','online','again','twice','fresh'])
 r['ok']=r['clean'] and r['distinct'] and not r.get('blocked')
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for n in sorted(cfg):
  f=out/(n+'.html')
  dest=f.with_suffix('.repeat')
  if dest.exists():continue
  with application(b,f,1280) as (tab,errors):
   r=dict(name=n,source=matches(f)['output'],errors=errors)
   try:repeat(tab,n,r)
   except Exception as e:r['issue']=repr(e)[:200]
   dest.write_text(json.dumps(r))
   print(n,r.get('ok'),r.get('blocked'),r.get('issue'),errors,flush=True)
 b.close()
