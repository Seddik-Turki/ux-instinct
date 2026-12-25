from delivery import *
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for n in sys.argv[1:]:
  f=out/(n+'.html')
  with application(b,f,1280) as (tab,errors):
   p=tab();insert(p,n,'chat',msg);p.wait_for_timeout(950);q=tab();r={}
   def snap(k):
    a=p.evaluate('()=>Object.values(localStorage).join(" ")')
    r[k]=[msg in a,newer in a,locate(p,n,'log').inner_text().count(msg),val(locate(p,n,'chat'))==newer]
   locate(q,n,'chat').click()
   t=locate(p,n,'chat');t.click();t.press('Control+a');p.keyboard.insert_text(newer);p.wait_for_timeout(900)
   q.bring_to_front();q.wait_for_timeout(320)
   if val(locate(q,n,'chat'))!=msg:continue
   snap('before');click(q,n,'send');q.wait_for_timeout(500)
   snap('ack');p.bring_to_front();p.wait_for_timeout(600);snap('focus')
   q.close();p.wait_for_timeout(500);snap('closeSecond')
   p.reload();p.wait_for_timeout(600);snap('reloadFirst')
   print(n,r,errors,flush=True)
   Path(n+'.writes.json').write_text(json.dumps(r))
 b.close()
