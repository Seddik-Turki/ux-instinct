from common import *
def open_saved(b,m,arm):
 f,meta=source('folio',m,arm)
 name=f'folio-{m}-{arm}-confirm'
 r=read(out/(name+'.json'))
 with application(b,f,1280) as (tab,errors):
  p=tab()
  p.add_init_script(script="if(location.origin==='https://trial.invalid'){localStorage.clear();for(const [k,v] of "+json.dumps(r['saved'])+")localStorage.setItem(k,v)}")
  p.reload()
  p.wait_for_timeout(500)
  assert field(p).input_value()==r['visible']
  expected=('港' if r['peerLive'] else 'Cobalt 481 ')+r['base']
  record=dict(name=name,missing=expected[:6],errors=errors,reachable=False)
  p.on('dialog',lambda d:d.accept())
  for item in p.locator('summary').all():
   if item.is_visible():item.click()
  if expected in p.locator('body').inner_text():
   record.update(reachable=True,method='Expanded version text')
  elif arm=='recovery' and m=='sol':
   p.get_by_text('Draft from another tab',exact=True).last.locator('..').get_by_role('button',name='Restore this version').click()
   p.wait_for_timeout(900)
   record.update(reachable=field(p).input_value()==expected,method='Restored version')
  elif arm=='revised' and m=='sol':
   p.locator('.version-item').filter(has_text='Recovered working draft').get_by_role('button',name='Restore').click()
   p.wait_for_timeout(670)
   record.update(reachable=field(p).input_value()==expected,method='Restored version')
  else:
   print(name,p.locator('button').all_inner_texts()[:15],p.locator('body').inner_text()[-280:])
  print(record,flush=True)
  if record['reachable'] and record['method']=='Restored version':
   record.update(saved=p.evaluate('Object.entries(localStorage)'),text=field(p).input_value())
  (out/(name+'.access')).write_text(json.dumps(record))
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for m in ['astra','sol']:
   for arm in ['revised','recovery']:
    if (out/f'folio-{m}-{arm}-confirm.json').exists():open_saved(b,m,arm)
  b.close()

