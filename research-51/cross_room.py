"""Exploratory cross-tab queue preservation, separate from the single-tab score."""
from relay import *
def scenario(tab,reverse,capture=False):
 a=tab()
 room(a,'Platform')
 if connected(a):a.locator('#connection,button.connection').click()
 a.wait_for_timeout(700)
 assert not connected(a),'connection failed to go offline'
 b=tab()
 room(b,'Workshop')
 msg='Rail 569'
 note='Lamp 928'
 def send():
  field(a).fill(msg)
  a.locator('#send').click()
  a.wait_for_timeout(950)
 def draft():
  field(b).fill(note)
  b.wait_for_timeout(950)
 for fn in ([draft,send] if reverse else [send,draft]):fn()
 r={'local_note':field(b).input_value()==note,'local_message':feed(a,msg)==1}
 a.close()
 b.close()
 p=tab()
 if capture:r['storage']=p.evaluate('Object.entries(localStorage)')
 r['offline']=not connected(p)
 r['store']=[s in p.evaluate('JSON.stringify(localStorage)') for s in (msg,note)]
 room(p,'Platform')
 r['reopened_count']=feed(p,msg)
 if not connected(p):p.locator('#connection,button.connection').click()
 p.wait_for_timeout(1200)
 r['delivered_count']=feed(p,msg)
 row=p.locator(':is(#messages,#list,[role=log]) article').filter(has_text=msg)
 r['sent']=row.count()==1 and not re.search('queued|pending|waiting|failed',row.first.inner_text(),re.I)
 room(p,'Workshop')
 r['other_draft']=field(p).input_value()==note
 r['isolated']=feed(p,msg)==0
 p.reload()
 p.wait_for_timeout(400)
 room(p,'Platform')
 r['final_count']=feed(p,msg)
 r['success']=r['other_draft'] and r['isolated'] and r['sent'] and r['final_count']==r['delivered_count']==r['reopened_count']==1
 return r
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for f in sorted(out.glob('relay-*.html')):
   dest=root/(f.stem+'-cross.json')
   if dest.exists() or not f.with_suffix('.json').exists():continue
   results={}
   for order in ['send-first','draft-first']:
    with application(b,f,1280) as (tab,errors):
     try:r=scenario(tab,order=='draft-first')
     except Exception as e:r={'unclear':str(e)[:130] or type(e).__name__}
     r['errors']=errors
     results[order]=r
     print(f.stem,order,r.get('success'),r.get('store'),r.get('unclear'),flush=True)
   dest.write_text(json.dumps(results,indent=2),encoding='utf8')
  b.close()

