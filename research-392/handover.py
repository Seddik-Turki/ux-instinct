from results import *
base=root/'recovery'
base.mkdir(exist_ok=True)
def hand(tab,n,r):
 p=tab();p.wait_for_timeout(800);p.set_default_timeout(4800)
 t=field(p,n,'note')
 before=value(t)
 write(p,t,paste)
 t=field(p,n,'chat')
 write(p,t,draft)
 t.press('End')
 suffix=' Keep the old thread.'
 start=time.monotonic()
 p.keyboard.insert_text(suffix)
 p.close(run_before_unload=False)
 r['ms']=round((time.monotonic()-start)*1000)
 q=tab();q.set_default_timeout(4800);q.wait_for_timeout(800)
 def capture(tag):
  r.setdefault('images',{})[tag]=sha(q.screenshot(path=base/(n+'.'+tag+'.jpg'),quality=75))
 t=field(q,n,'chat')
 r['draft']=value(t)
 capture('reopened')
 r['plan']=clean(value(field(q,n,'note')))==clean(paste+before)
 capture('plan')
 t=field(q,n,'chat')
 msg=draft+suffix
 r['restored']=value(t)==msg
 if not r['restored']:
  t.click();t.press('Control+a');q.keyboard.insert_text(msg);q.wait_for_timeout(480)
 button=loc(q,n,'send')
 r['enabled']=button.is_enabled()
 if r['enabled']:button.click()
 q.wait_for_timeout(500)
 def state():
  return [loc(q,n,'log').inner_text().count(msg),value(field(q,n,'chat'))]
 r['sent']=state()
 capture('sent')
 t=field(q,n,'chat');t.click();q.keyboard.press('Control+z');q.wait_for_timeout(350)
 r['undo']=state()
 capture('undo')
 q.reload(timeout=15000);q.wait_for_timeout(850)
 field(q,n,'chat')
 r['final']=state()
 capture('final')
 r['planFinal']=clean(value(field(q,n,'note')))==clean(paste+before)
def one(n):
 f=out/(n+'.html');dest=base/(n+'.json')
 if dest.exists():return
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  with application(b,f,1280) as (tab,errors):
   r=dict(source=matches(f)['output'],errors=errors)
   try:hand(tab,n,r)
   except Exception as ex:r['issue']=str(ex)[:150]
   dest.with_suffix('.issue' if 'issue' in r else '.json').write_text(json.dumps(r))
   print(n,r.get('issue'),r.get('plan'),r.get('restored'),r.get('sent'),r.get('undo'),r.get('final'),flush=True)
  b.close()
with ThreadPoolExecutor(2) as pool:list(pool.map(one,[n for n in cfg if not sys.argv[1:] or n in sys.argv[1:]]))



