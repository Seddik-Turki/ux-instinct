from probe import *
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for n in sys.argv[1:]:
  with application(b,out/(n+'.html'),1280) as (tab,errors):
   p=tab();msg='Check late retirement.'
   insert(p,n,'chat',msg);p.wait_for_timeout(1000);q=tab();assert val(locate(q,n,'chat'))==msg
   click(q,n,'send');p.bring_to_front()
   r={}
   def record(k):
    r[k]=[val(locate(p,n,'chat')),locate(p,n,'log').inner_text().count(msg),locate(p,n,'send').is_enabled()]
   p.wait_for_timeout(3200);record('late')
   locate(p,n,'intro').click();p.wait_for_timeout(600);record('blur')
   if r['blur'][0] and r['blur'][2]:click(p,n,'send')
   record('retry')
   p.reload();p.wait_for_timeout(550);record('reload')
   print(n,r,errors,flush=True)
   Path(n+'.stale.json').write_text(json.dumps(r))
 b.close()
