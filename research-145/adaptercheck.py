from preview import *
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in sorted(out.glob('show*-nudge.html')):
  dest=f.with_suffix('.adapted')
  if dest.exists() or not f.with_suffix('.json').exists():continue
  matches(f)
  p=b.new_page()
  r=dict(errors=[])
  p.on('pageerror',lambda e:r['errors'].append(str(e)[:120]))
  p.route('**/*',lambda route:route.fulfill(content_type='text/html',body='<iframe sandbox="allow-scripts" style="width:840px;height:680px"></iframe>'))
  p.goto('http://127.0.0.1/preview')
  try:
   p.locator('iframe').evaluate('(e,s)=>e.srcdoc=s',preview(f).replace('__SAVED__','[]'))
   p.wait_for_timeout(1200)
   r['fields']=[x.locator('textarea:visible,input:visible,[contenteditable=true]:visible').count() for x in p.frames]
  except Exception as e:r['issue']=repr(e)[:120]
  print(f.stem,r,flush=True)
  dest.write_text(json.dumps(r))
  p.close()
 b.close()

