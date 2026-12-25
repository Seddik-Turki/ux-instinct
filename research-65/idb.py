from verify import *
from edit import stale as changed
from retry import fault
def retired(tab,r,w):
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
 r['after']=state(q)
 q.close()
 p.bring_to_front()
 if field(p,1).count():
  field(p,1).focus()
  p.keyboard.press('Home')
  p.wait_for_timeout(400)
 r['staleView']=state(p)
 z=reopen(tab,p)
 r['pairs']=z.evaluate('Object.entries(localStorage)')
 r['notes']=z.evaluate('''async()=>new Promise((resolve,reject)=>{const req=indexedDB.open("folio-studio-journal",1);req.onsuccess=()=>{const all=req.result.transaction("notes").objectStore("notes").getAll();all.onsuccess=()=>{resolve(all.result);req.result.close()}};req.onerror=reject})''')
 resume(z)
 r['final']=state(z)
 r['resurrected']=r['final']['values']==[title,story]
 a=button(z,'archive')
 if a.count():a.click();z.wait_for_timeout(260)
 r['archive']=z.locator('body').inner_text()[:320]
 r['filed']=title.lower() in r['archive'].lower()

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
 r['notes']=z.evaluate('''async()=>new Promise((resolve,reject)=>{const req=indexedDB.open("folio-studio-journal",1);req.onsuccess=()=>{const all=req.result.transaction("notes").objectStore("notes").getAll();all.onsuccess=()=>{resolve(all.result);req.result.close()}};req.onerror=reject})''')
 resume(z)
 r['final']=state(z)
 r['changed']=r['final']['values'][1]==story+' plus ochre'
 r['pairs']=z.evaluate('Object.entries(localStorage)')
 r['resurrected']=r['final']['values']==[title,story]
 a=button(z,'archive')
 if a.count():a.click();z.wait_for_timeout(260)
 r['archive']=z.locator('body').inner_text()[:320]
 r['filed']=title.lower() in r['archive'].lower()

def failure(tab,r,w):
 p=tab()
 prepare(p)
 p.wait_for_timeout(500)
 p.evaluate("""()=>{window.restoreWrite=IDBDatabase.prototype.transaction;window.rejected=0;IDBDatabase.prototype.transaction=function(store,mode){if(mode!=='readwrite')return window.restoreWrite.apply(this,arguments);window.rejected++;throw new DOMException('No space','QuotaExceededError')}}""")
 button(p,'file entry').click()
 p.wait_for_timeout(260)
 r['attempts']=p.evaluate('window.rejected')
 r['message']=p.locator('body').inner_text()[:330]
 r['held']=state(p)['values']==[title,story]
 p.evaluate('()=>{IDBDatabase.prototype.transaction=window.restoreWrite}')
 if not r['held']:return
 button(p,'file entry').click()
 q=reopen(tab,p)
 resume(q)
 r['clear']=state(q)['values']==['','']
 a=button(q,'archive')
 if a.count():a.click();q.wait_for_timeout(260)
 r['filed']=q.locator('body').inner_text().lower().count(title.lower())==1

with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 f=root/'revision/folio2-astra-guided.html'
 data={}
 for case in [failure,retired,stale]:
  with application(b,f,1280) as (tab,errors):
   r=data[case.__name__]=dict(errors=errors)
   case(tab,r,1280)
   print(case.__name__,[(k,v) for k,v in r.items() if type(v)==bool or k in ['attempts','errors']],len(r.get('notes',[])),flush=True)
 f.with_suffix('.idb').write_text(json.dumps(data,indent=2))
 b.close()
