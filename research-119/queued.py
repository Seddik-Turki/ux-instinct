from exercise import *
later='Orchid 792'
def queue(tab,name,r):
 p,a=begin(tab,name,r)
 interact(p,'toggle',name)
 write(p,fields(p,name)[1],draft)
 interact(p,'send',name)
 p.wait_for_timeout(820)
 r['held']=values(p,name)[1]
 r['queuedCount']=getloc(p,'log',name).inner_text().count(draft)
 t=fields(p,name)[1]
 t.click()
 t.press('Control+a')
 p.keyboard.insert_text(later)
 p.wait_for_timeout(1100)
 r['nextDraft']=values(p,name)[1]
 for i in range(3):
  interact(p,'toggle',name)
  p.wait_for_timeout(840)
 r['after']=values(p,name)[1]
 p.close()
 u=tab()
 u.wait_for_timeout(760)
 interact(u,'home',name)
 log=getloc(u,'log',name).inner_text()
 r['end']=values(u,name)[1]
 r['count']=log.count(draft)
 r['leaked']=later in log
 r['protected']=r['end']==r['after']==r['nextDraft']==later and not r['leaked'] and r['count']==1
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for name in cfg:
  f=out/(name+'.html')
  matches(f)
  dst=f.with_suffix('.queued')
  if dst.exists():continue
  with application(b,f,1280) as (tab,errors):
   r=dict(errors=errors)
   try:queue(tab,name,r)
   except Exception as e:r['issue']=repr(e)[:160]
   dst.write_text(json.dumps(r))
   print(dst.name,r.get('count'),r.get('protected'),r.get('issue'),flush=True)
 b.close()
