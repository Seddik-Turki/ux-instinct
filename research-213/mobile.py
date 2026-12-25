from views import *
check=get(root/'layout.py').split('check=r"""')[1].split('"""')[0]
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in sorted(out.glob('show*.390')):
  app=f.with_suffix('.html')
  dest=f.with_suffix('.mobile')
  if dest.exists():continue
  with application(b,app,390) as (tab,errors):
   p=tab()
   p.set_default_timeout(4100)
   r=dict(source=matches(app)['output'],errors=errors)
   try:
    p.wait_for_timeout(820)
    c=p.locator('canvas:visible').first
    for view in views:
     camera(p,f.stem,view)
     pick(p,f.stem,'sculpture')
     c.scroll_into_view_if_needed()
     p.wait_for_timeout(380)
     r[view]=p.evaluate(check)
     c.screenshot(path=f.with_suffix('.phone'+view+'.jpg'),type='jpeg',quality=90)
   except Exception as ex:r['issue']=repr(ex)[:190]
   dest.write_text(json.dumps(r))
   print(f.stem,r.get('issue'),[r[k]['hits'] for k in views if k in r],flush=True)
 b.close()
