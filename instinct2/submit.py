"""Separate diagnostic probes. Never used in main totals."""
from corrected_checks import *
def audit(b,uid):
 c=b.new_context(service_workers='block',viewport={'width':1350,'height':900})
 from deck import pagecode
 code=pagecode(uid)
 c.route('**/*',lambda r:r.fulfill(body=code,content_type='text/html; charset=utf-8') if r.request.url.startswith('https://trial.invalid/') and r.request.resource_type=='document' else r.abort())
 p=c.new_page();p.on('dialog',lambda d:d.accept());p.set_default_timeout(1500)
 L=p.locator;wait=p.wait_for_timeout
 out={'id':uid}
 def f(s):return L('[data-'+s+']:visible').first
 def click(a):
  if not a.count() or not a.is_enabled():return False
  a.click();wait(180);return True
 try:
  p.goto('https://trial.invalid/');wait(230)
  if uid.startswith('shop'):
   if not f('add').count():click(f('product'))
   sku=f('add').get_attribute('data-add')
   click(f('add'))
   if not f('minus').count():
    if L('dialog[open],[aria-modal=true]:visible').count():p.keyboard.press('Escape');wait(170)
    click(f('cart'))
   can=click(f('minus'))
   visible=f('minus').count()
   u=p.get_by_role('button',name=re.compile('undo|restore',re.I)).first
   out['zero']='minimum protected' if visible and not can else 'line remains' if visible else 'removed'
   if not visible:
    if u.count() and u.is_visible():
     u.focus();p.keyboard.press('Enter');wait(240)
     if not f('minus').count():click(f('cart'))
     out['zero']='keyboard undo worked' if f('minus').count() and f('minus').get_attribute('data-minus')==sku else 'keyboard undo failed'
    else:out['zero']='removed without visible undo'
  else:
   old=f('pick').get_attribute('data-pick')
   click(f('pick'))
   if not click(f('next')):raise ValueError('no next')
   new=f('pick').get_attribute('data-pick')
   if old==new:raise ValueError('page unchanged')
   click(f('pick'));wait(130)
   # Prefer the bulk editor when distinguishable from filters.
   statuses=p.evaluate('ids=>db.orders.filter(o=>ids.includes(o.id)).map(o=>o.status)',[old,new])
   target=next(x for x in ['Packed','Shipped','New'] if x not in statuses)
   out['target']=target
   for s in reversed(L('select:visible').all()):
    opts=s.locator('option').all_text_contents()
    if any(target.lower() in x.lower() for x in opts) and not any('all' in x.lower() for x in opts):
     v=next(i for i,x in enumerate(opts) if target.lower() in x.lower())
     s.select_option(index=v);break
   change=p.get_by_role('button',name=re.compile('apply|update|mark.*packed|set.*packed|^packed$|change status|move to',re.I))
   scoped=L('.bulk:visible').get_by_role('button',name=re.compile('apply|update|change status|move to',re.I))
   if not p.evaluate('__bench.log.length'):click(scoped.first if scoped.count() else change.first)
   dlg=L('dialog[open]:visible,[role=dialog]:visible').first
   if dlg.count():
    out['confirm']=dlg.inner_text()[:170]
    txt=dlg.locator('input:visible').first
    if txt.count():txt.fill('UPDATE')
    click(dlg.get_by_role('button',name=re.compile('confirm|apply|^update',re.I)).last)
   wait(500)
   ids=p.evaluate("__bench.log.filter(x=>x.op==='update').map(x=>x.args[0])")
   out['payload']='no update observed' if not ids else 'hidden ID submitted' if any(old in x for x in ids) else 'only current selection' if ids==[[new]] else 'other payload'
   out['ids']=ids
 except Exception as e:out['error']=str(e)[:100]
 finally:c.close()
 return out
def work(ids):
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='chrome')
  for uid in ids:
   path=P('verified',uid+'.json')
   if not path.exists():path.write_text(json.dumps(audit(b,uid)))
  b.close()
if __name__=='__main__':
 P('verified').mkdir(exist_ok=True)
 ids=[p.stem for d in ['prior','runs'] for p in P(d).glob('*.html') if p.stem.startswith(('orders',))]
 with ThreadPoolExecutor(3) as pool:list(pool.map(work,[ids[i::3] for i in range(3)]))
 print(len(ids))

