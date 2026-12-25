"""Two same-origin pages with real browser storage. All requests fulfilled offline."""
from form_cross import *
def attempt(b,f,same):
 ctx=b.new_context(offline=True,viewport={'width':1280,'height':860},service_workers='block')
 src=wrap(f.read_text(encoding='utf8'))
 src=re.sub('<script>.*?</script>','',src,count=1,flags=re.S)
 assert 'Object.defineProperty(window' not in src
 url='https://example.invalid/entry'
 ctx.route('**/*',lambda route:route.fulfill(body=src,content_type='text/html') if route.request.url==url else route.abort())
 dialogs=[]
 def dismiss(d):
  dialogs.append(d.type)
  d.dismiss()
 def tab():
  p=ctx.new_page()
  p.on('dialog',dismiss)
  p.set_default_timeout(6500)
  p.goto(url)
  start(p)
  return p
 def open_entry(p,i):
  p.locator('article').nth(i).locator('button').first.click()
 def edit(p,label):
  field=p.locator('#title,[name=title]') if p.locator('#title,[name=title]').is_visible() else p.locator('#needs,[name=needs]')
  field.fill(label)
 def commit(p):
  import time
  t=time.monotonic()
  p.get_by_role('button',name=re.compile('Save draft',re.I)).click()
  delay=round(time.monotonic()-t,2)
  p.wait_for_timeout(300)
  return delay
 try:
  a=tab()
  btab=tab()
  open_entry(a,0)
  open_entry(btab,0 if same else 1)
  edit(btab,'Remote edit 117')
  commit(btab)
  assert 'Remote edit 117' in str(saved(btab)),'failed to establish remote change'
  a.bring_to_front()
  edit(a,'Local edit 482')
  delay=commit(a)
  def records(page):
   return [row for k,v in saved(page) if v.startswith('[') for row in json.loads(v) if isinstance(row,dict) and 'id' in row]
  data=str(records(a))
  local_value=a.locator('#title,#needs,[name=title],[name=needs]').evaluate_all("els=>els.map(e=>e.value)")
  warnings=bool(dialogs or re.search(r'newer|other tab|another tab|changed elsewhere|conflict|updated elsewhere|review changes|overwrit',a.locator('body').inner_text(),re.I))
  r=dict(save_click_seconds=delay,remote_still_stored='Remote edit 117' in data,local_stored='Local edit 482' in data,local_in_field='Local edit 482' in local_value,warning=warnings)
  if same and r['local_stored'] and r['remote_still_stored']:
   r['automatic_copy_count']=len(records(a))
   r['automatic_copy_ids']=len(set(v['id'] for v in records(a)))
   r['titles_after_reload']=len(entries(tab()))
  if same:
   copy=a.get_by_role('button',name=re.compile('fresh copy|save a copy|save as copy',re.I))
   r['can_copy']=bool(copy.count())
   if copy.count():
    copy.first.click()
    a.wait_for_timeout(300)
    rows=records(a)
    r['separate_ids']=len(rows)==len(set(v['id'] for v in rows))==3
    r['both_after_copy']=all(label in str(rows) for label in ['Remote edit 117','Local edit 482'])
    r['copy_opened']='Local edit 482' in a.locator('#title,#needs,[name=title],[name=needs]').evaluate_all('els=>els.map(e=>e.value)').__str__()
    c=tab()
    r['visible_after_reopen']=len(entries(c))==3
    if r['visible_after_reopen']:
     c.locator('article').filter(has_text=re.compile('copy',re.I)).first.locator('button').first.click()
     r['copy_reopened']='Local edit 482' in str(c.locator('#title,#needs,[name=title],[name=needs]').evaluate_all('els=>els.map(e=>e.value)'))
  return r
 finally:ctx.close()
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  results={}
  for f in sorted(out.glob('resume*.html')):
   results[f.stem]={}
   for label in ('different','same'):
    try:r=attempt(b,f,label=='same')
    except Exception as e:r=dict(inconclusive=str(e)[:590])
    print(f.stem,label,r,flush=True)
    results[f.stem][label]=r
  b.close()
 (root/'copy-check.json').write_text(json.dumps(results,indent=2))
