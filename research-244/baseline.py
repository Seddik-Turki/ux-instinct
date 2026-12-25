from workflow import *
def single(tab,name,r):
 def openapp():
  p=tab()
  p.set_default_timeout(5000)
  p.wait_for_timeout(780)
  interact(p,'home',name)
  return p
 p=openapp()
 write(p,fields(p,name)[1],draft)
 p.wait_for_timeout(780)
 t=edit(p,name)
 old=t.input_value()
 write(p,t,marker)
 if 'save' in cfg[name]:interact(p,'save',name)
 p.wait_for_timeout(700)
 r['before']=draft_value(p,name)
 p.close()
 p=openapp()
 r['draft']=draft_value(p,name)==draft
 r['edit']=edit(p,name).input_value()==marker+old
 r['pass']=r['draft'] and r['edit'] and draft not in getloc(p,'log',name).inner_text()
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for name in cfg:
  if len(sys.argv)>1 and sys.argv[1]!=name:continue
  f=out/(name+'.html')
  dest=f.with_suffix('.single')
  if dest.exists():continue
  with application(b,f,1280) as (tab,errors):
   r=dict(source=matches(f)['output'],errors=errors)
   try:single(tab,name,r)
   except Exception as e:r['issue']=repr(e)[:160]
   dest.write_text(json.dumps(r))
   print(name,r.get('pass'),r.get('issue'),flush=True)
 b.close()
