from arrows import *
def trial(p,name,r):
 p.set_default_timeout(4400)
 p.wait_for_timeout(740)
 start=r['start']=coords(p,name)
 btn=control(p,name,'piano')
 r['reachable']=False
 for i in range(35):
  if focus(btn):
   r['reachable']=True
   r['tabs']=i
   break
  p.keyboard.press('Tab')
 if not r['reachable']:return
 r['activate']=press(p,name,'Enter')
 r['moved']=press(p,name,'ArrowRight')
 r['focus']=focus(control(p,name,'piano'))
 r['undo']=press(p,name,'Control+z')
 r['redo']=press(p,name,'Control+Shift+z')
 r['pass']=r['focus'] and r['activate']==start and change(start,r['moved'],1)
 r['history']=r['pass'] and r['undo']==start and r['redo']==r['moved']
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in sorted(out.glob('show*.html')):
  if sys.argv[1] not in f.stem:continue
  dest=Path(f.stem+'.tab')
  if dest.exists():continue
  with application(b,f,1280) as (tab,errors):
   r=dict(source=matches(f)['output'],errors=errors)
   try:trial(tab(),f.stem,r)
   except Exception as e:r['issue']=repr(e)[:170]
   dest.write_text(json.dumps(r))
   print(f.stem,r.get('tabs'),r.get('pass'),r.get('history'),r.get('issue'),flush=True)
 b.close()
