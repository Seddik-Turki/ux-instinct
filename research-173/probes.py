from workflow import *
from queued import queue
for mod,entry,dest in [('continuity','run_case','continued'),('interrupt','trial','interrupted'),('chat_history','check','history_test'),('stale','trial','stale_test')]:
 exec(get(root/(mod+'.py')).split('with sync_playwright()')[0])
 globals()[dest]=globals()[entry]
from workflow import cross
def editing(tab,name,r):
 p=tab()
 p.wait_for_timeout(710)
 interact(p,'home',name)
 write(p,fields(p,name)[1],draft)
 t=edit(p,name)
 a=t.input_value()
 assert a
 write(p,t,marker)
 t.press('Control+z')
 p.wait_for_timeout(390)
 r['undo']=t.input_value()==a and draft_value(p,name)==draft
 t.press('Control+Shift+z')
 p.wait_for_timeout(390)
 r['redo']=t.input_value()==marker+a and draft_value(p,name)==draft
 if t.input_value()==a:write(p,t,marker)
 commit(p,name)
 r['saved']=confirm_method(p,name) and draft_value(p,name)==draft
 interact(p,'other',name)
 r['separate']=not confirm_method(p,name) and draft_value(p,name)==''
 interact(p,'home',name)
 r['back']=confirm_method(p,name) and draft_value(p,name)==draft
 p.close()
 q=tab()
 q.wait_for_timeout(680)
 interact(q,'home',name)
 r['label']=confirm_method(q,name)
 r['draft']=draft_value(q,name)==draft
 r['pass']=all(r[k] for k in ['undo','redo','saved','separate','back','label','draft'])
exec('def swift(tab,name,r,care):'+get(root.parent/'research-151'/'rapid.py').split('def trial(tab,name,r,care):')[1].split('with sync_playwright()')[0].replace("  if 'edit' in cfg[name] and not fields(p,name)[0].is_visible():getloc(p,'edit',name).click()", "  edit(p,name)").replace(" if care:commit(p,name)", " if care:commit(p,name)\n if care and 'chatTab' in cfg[name]:interact(p,'chatTab',name)"))
modes={'online':(continued,False),'offline':(continued,True),'edit':(editing,),'keys':(history_test,'keys'),'browser':(history_test,'browser'),'cross':(cross,),'queue':(queue,),'interrupt':(interrupted,),'rapid':(swift,False),'choose':(swift,True),'stale':(stale_test,)}
def test(b,name,mode):
 f=out/(name+'.html')
 matches(f)
 target=f.with_suffix('.'+mode)
 if target.exists():return
 with application(b,f,1280) as (tab,errors):
  r=dict(errors=errors,source=sha(f.read_bytes()))
  fun,*args=modes[mode]
  try:
   if fun is history_test:fun(tab,name,args[0],r)
   else:fun(tab,name,r,*args)
  except Exception as e:r['issue']=repr(e)[:220]
  target.write_text(json.dumps(r))
  print(name,mode,r.get('pass',r.get('both',r.get('protected'))),r.get('issue'),errors[:1],flush=True)
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for name in cfg:
   if sys.argv[1] not in name:continue
   for mode in sys.argv[2:] or modes:test(b,name,mode)
  b.close()

