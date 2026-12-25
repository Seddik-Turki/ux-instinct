from verify import *
def stale(tab,r,w):
 p=tab()
 prepare(p)
 p.wait_for_timeout(600)
 q=tab()
 resume(q)
 r['shared']=state(q)['values']==[title,story]
 if not r['shared']:return
 q.bring_to_front()
 button(q,'file entry').click()
 q.wait_for_timeout(500)
 a=button(q,'archive')
 if a.count() and a.is_enabled():a.click();q.wait_for_timeout(300)
 r['beforeArchive']=q.locator('body').inner_text()[:320]
 r['confirmed']=title.lower() in r['beforeArchive'].lower()
 r['after']=state(q)
 q.close()
 p.bring_to_front()
 if field(p,1).count():
  field(p,1).focus()
  p.keyboard.press('Control+End')
  p.keyboard.type(' plus ochre')
  p.wait_for_timeout(400)
 r['staleView']=state(p)
 z=reopen(tab,p)
 resume(z)
 r['final']=state(z)
 r['changed']=r['final']['values'][1]==story+' plus ochre'
 r['pairs']=z.evaluate('Object.entries(localStorage)')
 r['resurrected']=r['final']['values']==[title,story]
 a=button(z,'archive')
 if a.count():a.click();z.wait_for_timeout(260)
 r['archive']=z.locator('body').inner_text()[:320]
 r['filed']=title.lower() in r['archive'].lower()
def fault(tab,r,w):
 p=tab()
 prepare(p)
 p.wait_for_timeout(500)
 p.evaluate("""()=>{window.restoreWrite=Storage.prototype.setItem;window.rejected=0;Storage.prototype.setItem=function(){window.rejected++;throw new DOMException('No space','QuotaExceededError')}}""")
 button(p,'file entry').click()
 p.wait_for_timeout(260)
 r['attempts']=p.evaluate('window.rejected')
 r['message']=p.locator('body').inner_text()[:330]
 r['held']=state(p)['values']==[title,story]
 p.evaluate('()=>{Storage.prototype.setItem=window.restoreWrite}')
 if not r['held']:return
 button(p,'file entry').click()
 q=reopen(tab,p)
 resume(q)
 r['clear']=state(q)['values']==['','']
 a=button(q,'archive')
 if a.count():a.click();q.wait_for_timeout(260)
 r['filed']=q.locator('body').inner_text().lower().count(title.lower())==1
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for k,m,a in plan:
   f=out/(k+'-'+m.split('-')[-1]+'-'+a+'.html')
   dest=f.with_suffix('.edit')
   if dest.exists():continue
   until=time.monotonic()+410
   while not f.with_suffix('.json').exists():
    if time.monotonic()>until:raise TimeoutError
    time.sleep(3)
   if not f.exists():continue
   matches(f)
   data={}
   for test in [stale]:
    r=data[test.__name__]={}
    with application(b,f,1280) as (tab,errors):
     r['errors']=errors
     try:test(tab,r,1280)
     except Exception as exc:r['review']=str(exc)[:200]
   dest.write_text(json.dumps(data,indent=2))
   print(f.stem,[(k,v.get('filed'),v.get('resurrected'),v.get('review')) for k,v in data.items()],flush=True)
  b.close()
