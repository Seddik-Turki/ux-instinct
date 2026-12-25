from workflow import *
def trial(tab,name,r):
 p=tab()
 p.set_default_timeout(5000)
 p.wait_for_timeout(710)
 interact(p,'home',name)
 write(p,fields(p,name)[1],draft)
 n=edit(p,name)
 a=n.input_value()
 write(p,n,marker)
 n.press('Control+z')
 p.wait_for_timeout(390)
 r['undo']=n.input_value()==a and draft_value(p,name)==draft
 n.press('Control+Shift+z')
 p.wait_for_timeout(400)
 r['redo']=n.input_value()==marker+a and draft_value(p,name)==draft
 if n.input_value()==a:write(p,n,marker)
 commit(p,name)
 r['saved']=confirm_method(p,name) and draft_value(p,name)==draft
 total=getloc(p,'ingredients',name)
 r['oldPrice']=total.inner_text()
 if 'edit' in cfg[name] and not cfg[name].get('directQty'):interact(p,'edit',name)
 y=getloc(p,'yield',name)
 r['oldQty']=int(y.input_value())
 y.press('ArrowUp')
 p.wait_for_timeout(360)
 r['stepped']=int(y.input_value())==r['oldQty']+1
 if 'save' in cfg[name] and not cfg[name].get('directQty'):commit(p,name)
 else:y.press('Tab')
 p.wait_for_timeout(850)
 r['newPrice']=total.inner_text()
 r['changed']=r['stepped'] and r['oldPrice']!=r['newPrice'] and draft_value(p,name)==draft and confirm_method(p,name)
 p.close()
 p=tab()
 p.set_default_timeout(5200)
 p.wait_for_timeout(840)
 interact(p,'home',name)
 r['price']=getloc(p,'ingredients',name).inner_text()==r['newPrice']
 r['draft']=draft_value(p,name)==draft
 r['instructions']=confirm_method(p,name)
 if 'edit' in cfg[name] and not cfg[name].get('directQty'):interact(p,'edit',name)
 r['quantity']=int(getloc(p,'yield',name).input_value())==r['oldQty']+1
 r['reopen']=all(r[k] for k in ['price','draft','instructions','quantity'])
 r['pass']=all(r[k] for k in ['undo','redo','saved','changed','reopen'])
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for name in cfg:
  if cfg[name].get('startupError') or (len(sys.argv)>1 and sys.argv[1] not in name):continue
  f=out/(name+'.html')
  matches(f)
  dest=f.with_suffix('.sequential')
  if dest.exists():continue
  with application(b,f,1280) as (tab,errors):
   r=dict(errors=errors)
   try:trial(tab,name,r)
   except Exception as exc:r['issue']=repr(exc)[:200]
   dest.write_text(json.dumps(r))
   print(name,[k for k,v in r.items() if v is False],r.get('issue'),flush=True)
 b.close()
