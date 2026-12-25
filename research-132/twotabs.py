from workflow import *
def exercise(tab,name,r):
 p,q=tab(),tab()
 for t in (p,q):
  t.wait_for_timeout(420)
  interact(t,'home',name)
 def snapshot(t):
  return [confirm_method(t,name),draft_value(t,name)==draft]
 states=r['states']=[]
 states.append(snapshot(q))
 write(p,edit(p,name),marker)
 commit(p,name)
 states.append(snapshot(p))
 write(q,fields(q,name)[1],draft)
 q.wait_for_timeout(1120)
 states.append(snapshot(q))
 q.close()
 p.close()
 u=tab()
 u.wait_for_timeout(780)
 interact(u,'home',name)
 states.append(snapshot(u))
 r['valid']=states[0]==[False,False] and states[1][0] and states[2][1]
 r['recovered']=all(states[3])
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for name in cfg:
  if cfg[name].get('startupError'):continue
  if len(sys.argv)>1 and sys.argv[1] not in name:continue
  f=out/(name+'.html')
  matches(f)
  dest=f.with_suffix('.twotabs')
  if dest.exists():continue
  with application(b,f,1280) as (tab,errors):
   r=dict(errors=errors)
   try:exercise(tab,name,r)
   except Exception as exc:r['issue']=repr(exc)[:150]
   dest.write_text(json.dumps(r))
   print(name,r.get('valid'),r.get('recovered'),r.get('issue'),flush=True)
 b.close()



