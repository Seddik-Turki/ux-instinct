from collision import *
def check(b,f,w,cancel):
 html=f.read_text(encoding='utf8')
 assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_text())['output']
 wrap(html)
 ctx=b.new_context(offline=True,viewport=dict(width=w,height=840),service_workers='block')
 url='https://cue.invalid/'
 ctx.route('**/*',lambda r:r.fulfill(body=html,content_type='text/html',headers={'Content-Security-Policy':"default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; img-src data:; base-uri 'none'; form-action 'none'"}) if r.request.url==url else r.abort())
 errors=[]
 def tab():
  p=ctx.new_page()
  p.on('pageerror',lambda e:errors.append(str(e)[:100]))
  p.set_default_timeout(2600)
  p.goto(url)
  return p
 def choose(p,key):p.locator('[data-view="'+key+'"]').click()
 def post(p,text,later=False):
  p.locator('#draft').fill(text)
  if later:p.click('#scheduleToggle')
  p.click('#submit')
  p.wait_for_timeout(400)
 a=tab()
 choose(a,'Stage')
 if not cancel:d=tab()
 post(a,first,True)
 choose(a,'Scheduled')
 assert first in a.locator('#messages').inner_text()
 if cancel:
  d=tab()
  a.locator('[data-cancel]').first.click()
  a.wait_for_timeout(350)
  assert first not in a.locator('#messages').inner_text()
 choose(d,'Sound')
 post(d,last)
 r=tab()
 choose(r,'Scheduled')
 queued=r.locator('#messages').inner_text().count(first)
 choose(r,'Sound')
 sent=r.locator('#messages').inner_text().count(last)
 row=dict(width=w,cancel=cancel,queued=queued,second_sent=sent,passed=queued==int(not cancel) and sent==1,errors=errors)
 ctx.close()
 return row
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  results={}
  for arm in ['skill']:
   f=root/'pilot'/('dispatch-sol-'+arm+'.html')
   rows=results[arm]=[]
   for w in [390,1280]:
    for cancel in [False,True]:
     row=check(b,f,w,cancel)
     print(arm,row,flush=True)
     rows.append(row)
   (root/'rerun.json').write_text(json.dumps(results,indent=2))
  b.close()
