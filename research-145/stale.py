from exercise import *
def trial(tab,name,r):
 def open_app():
  p=tab()
  p.set_default_timeout(4800)
  p.wait_for_timeout(600)
  interact(p,'home',name)
  return p
 def current(p):return fields(p,name)[1].input_value()
 def replace(p,value):
  t=fields(p,name)[1]
  t.click()
  t.press('Control+a')
  p.keyboard.insert_text(value)
  p.wait_for_timeout(900)
  assert current(p)==value
 old='Cuttings 305'
 new='Seedlings 743'
 a=open_app()
 replace(a,old)
 b=open_app()
 r['inherited']=current(b)
 replace(b,new)
 r['first']=current(a)
 r['second']=current(b)
 b.close()
 a.bring_to_front()
 a.wait_for_timeout(350)
 r['oldTab']=current(a)
 interact(a,'other',name)
 r['elsewhere']=current(a)
 a.close()
 c=open_app()
 r['final']=current(c)
 transcript=getloc(c,'log',name).inner_text()
 r['private']=new not in transcript and old not in transcript
 r['pass']=r['inherited']==old and r['second']==new and r['final']==new and r['elsewhere']=='' and r['private']
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for name in cfg:
  if cfg[name].get('startupError') or (len(sys.argv)>1 and sys.argv[1] not in name):continue
  f=out/(name+'.html')
  matches(f)
  dest=f.with_suffix('.stale')
  if dest.exists():continue
  with application(b,f,1280) as (tab,errors):
   r=dict(errors=errors)
   try:trial(tab,name,r)
   except Exception as e:r['issue']=repr(e)[:165]
   dest.write_text(json.dumps(r))
   print(name,r.get('pass'),r.get('final'),r.get('issue'),flush=True)
 b.close()
