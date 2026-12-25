from workflow import *
n=297
def test(tab,name,r):
 p=start(tab,name)
 on=mode(p,name)
 act(p,name,'toggle')
 off=mode(p,name)
 r['off']=off!=on
 def capture(k):
  p.wait_for_timeout(580)
  val=value(field(p,name,'chat'))
  text=loc(p,name,'log').inner_text()
  r[k]=dict(chat=val,count=text.count(draft),leak=second in text,online=networkflag(mode(p,name))==networkflag(on))
 for i in ['one','two']:
  write(p,field(p,name,'chat'),draft)
  r[i+'Ready']=value(field(p,name,'chat'))==draft
  if not r[i+'Ready']:return
  if loc(p,name,'send').is_enabled():act(p,name,'send')
  else:r['blocked']=i
  capture(i)
 write(p,field(p,name,'chat'),second)
 capture('next')
 for k in ['firstConnect','offline','again']:
  act(p,name,'toggle')
  p.wait_for_timeout(790)
  capture(k)
 p.close()
 p=start(tab,name)
 capture('opened')
 r['setup']=r['off'] and r['oneReady'] and r['twoReady'] and r['firstConnect']['online'] and not r['offline']['online'] and r['again']['online']
 r['twice']=r['one']['count']==1 and r['two']['count']==2 and not r['two']['chat']
 r['stable']=r['twice'] and all(r[k]['count']==2 and not r[k]['leak'] for k in ['next','firstConnect','offline','again','opened'])
 r['draft']=all(r[k]['chat']==second for k in ['next','firstConnect','offline','again','opened'])
 r['pass']=r['setup'] and r['stable'] and r['draft']
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for name in sorted(cfg):
  if len(sys.argv)>1 and sys.argv[1] not in name:continue
  f=out/(name+'.html')
  dest=f.with_suffix('.repeat')
  if dest.exists() or not f.with_suffix('.peer').exists():continue
  with application(b,f,1280) as (tab,errors):
   r=dict(errors=errors,source=matches(f)['output'])
   try:test(tab,name,r)
   except Exception as e:r['issue']=repr(e)[:190]
   dest.write_text(json.dumps(r))
   print(n,name,r.get('setup'),r.get('stable'),r.get('draft'),r.get('issue'),flush=True)
 b.close()
