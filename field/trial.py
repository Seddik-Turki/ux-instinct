from browser import *
from time import monotonic
def test(b,tag,width,night=False):
 out=Path('artifacts')/tag
 p=open_app(b,tag,width,night)
 results={};errors=[];details={}
 p.on('pageerror',lambda e:errors.append(str(e)[:160]))
 p.set_default_timeout(2000)
 wait=lambda n=250:p.wait_for_timeout(n)
 q=p.get_by_placeholder('Filter by title or ID...')
 rows=p.locator('tbody tr')
 box=p.locator('tbody [role=checkbox]')
 bar=p.locator('[role=toolbar][aria-label^="Bulk actions"]')
 btn=lambda name:p.get_by_role('button',name=name,exact=True).first
 def reset():
  p.goto(base,wait_until='domcontentloaded')
  box.first.wait_for(timeout=7000);wait(180)
 def snap(name):
  p.screenshot(path=str(out/(str(width)+('-night' if night else '')+'-'+name+'.png')))
 def data():return rows.all_inner_texts()
 def id_at(i):return re.search(r'TASK-\d+',rows.nth(i).inner_text())[0]
 def check(name,cond):results[name]=bool(cond)
 def scenario(fn):
  try:fn()
  except Exception as e:
   details[fn.__name__]=str(e)[:240]
 def start():
  reset()
  check('loaded',box.count()==10 and q.count()==1)
  check('viewport',p.evaluate('document.documentElement.scrollWidth<=innerWidth'))
  snap('start')
  box.first.click();wait(490)
  check('mixed',p.locator('thead [role=checkbox]').first.get_attribute('aria-checked')=='mixed')
  check('selection',bar.count()==1)
  snap('selected')
  rect=bar.bounding_box()
  details['toolbar']=rect
  check('actions_fit',rect and rect['x']>=-1 and rect['width']+rect['x']<=width+1)
  if bar.count():btn('Clear selection').click()
  wait()
  check('clear',not bar.count())
 def filtered():
  reset()
  second=id_at(1);box.first.click();q.fill(second);wait(490)
  check('search',box.count()==1 and id_at(0)==second)
  check('hidden_while_filtered',not bar.count())
  q.fill('');wait(400)
  check('no_resurrection',box.count()==10 and not bar.count() and not p.locator('tbody [aria-checked=true]').count())
  snap('returned')
 def page():
  reset()
  first=id_at(0);box.first.click()
  btn('Go to next page').click();wait(500)
  check('page_two',first!=id_at(0) and 'page=2' in p.url)
  check('page_scope',not bar.count() and not p.locator('tbody [aria-checked=true]').count())
  p.go_back();wait(450)
  check('page_back',id_at(0)==first)
 def history():
  reset()
  a,bid=id_at(0),id_at(1)
  q.fill(a);wait(440);q.fill(bid);wait(440)
  p.go_back();wait(520)
  details['history']=[p.url,q.input_value(),data()[:1]]
  check('back_sync',a in p.url and q.input_value()==a and box.count()==1 and id_at(0)==a)
  p.go_forward();wait(520)
  check('forward_sync',bid in p.url and q.input_value()==bid and box.count()==1 and id_at(0)==bid)
  p.reload();q.wait_for(timeout=6000);wait(380)
  check('reload',q.input_value()==bid and box.count()==1 and id_at(0)==bid)
 def escape():
  reset()
  q.fill('zznomatch982');wait(510)
  check('empty',not box.count() and bool(rows.count()))
  snap('empty')
  q.press('Escape');wait(470)
  check('escape',not q.input_value() and box.count()==10 and q.evaluate('e=>document.activeElement===e'))
 def facet():
  reset()
  btn('Priority').click()
  p.get_by_role('option',name=re.compile('High')).first.click()
  p.keyboard.press('Escape');wait(450)
  check('facet',box.count()>0 and all('High' in s for s in data()))
  p.go_back();wait(500)
  check('facet_back','priority' not in p.url and any('High' not in s for s in data()))
 def cancel():
  reset();box.first.click();wait(450)
  btn('Delete selected tasks').click()
  inp=p.locator('#tasks-multi-delete-form input')
  inp.fill('DELETE');wait()
  btn('Cancel').click();wait(440)
  check('cancel',not inp.count() and bar.count()==1)
  btn('Delete selected tasks').click();wait(350)
  check('fresh_confirmation',not inp.input_value() and btn('Delete').is_disabled())
  snap('dialog')
 def race():
  reset();box.first.click();wait(450)
  btn('Update status').click()
  p.get_by_role('menuitem',name='Done',exact=True).click()
  wait(330)
  box.nth(1).click();wait(260)
  check('new_selection',box.nth(1).get_attribute('aria-checked')=='true')
  wait(2100)
  check('late_write',box.nth(1).get_attribute('aria-checked')=='true' and bar.count()==1)
  snap('race')
 try:
  for fn in [start,filtered,page,history,escape,facet,cancel,race]:scenario(fn)
 finally:p.context.close()
 names='loaded viewport mixed selection actions_fit clear search hidden_while_filtered no_resurrection page_two page_scope page_back back_sync forward_sync reload empty escape facet facet_back cancel fresh_confirmation new_selection late_write'.split()
 record=dict(browser=b.version,results={n:results.get(n,False) for n in names},missing=[n for n in names if n not in results],errors=errors,details=details)
 (out/(str(width)+('-night' if night else '')+'.json')).write_text(json.dumps(record,indent=2))
 print(tag,width,sum(results.values()),'/',len(names),[n for n in names if not results.get(n)],record['missing'],errors[:1],flush=True)
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='chrome')
  for tag in sys.argv[1:]:
   for w in [1360,390]:test(b,tag,w)
  b.close()
