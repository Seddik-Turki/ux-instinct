from collision import *
def check(b,f,w,race):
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
 a=tab()
 choose(a,'Stage')
 post(a,first,True)
 a.wait_for_timeout(400)
 choose(a,'Scheduled')
 a.fill('#draft',last)
 from datetime import datetime,timedelta
 due=(datetime.fromisoformat(a.input_value('#sendAt'))+timedelta(hours=1)).isoformat(timespec='minutes')
 dialogs=[]
 def reply(d):
  dialogs.append(d.type)
  d.accept(due)
 a.on('dialog',reply)
 if race:
  a.evaluate("""value=>{window.prompt=()=>{document.getElementById('advance').click();return value}}""",due)
 a.click('[data-edit]')
 a.wait_for_timeout(400)
 status=a.locator('#status').inner_text()
 if not race:a.click('#advance')
 a.wait_for_timeout(400)
 pending=a.locator('#messages').inner_text().count(first)
 draft=a.locator('#draft').input_value()==last
 a.click('#advance')
 a.wait_for_timeout(400)
 r=tab()
 choose(r,'Stage')
 copies=r.locator('#messages').inner_text().count(first)
 choose(r,'Scheduled')
 after=r.locator('#messages').inner_text().count(first)
 row=dict(width=w,simulated_interleave=race,dialogs=dialogs,status=status,pending_after_first_hour=pending,draft_preserved=draft,copies=copies,after=after,errors=errors)
 ctx.close()
 return row
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 rows=[]
 for w in [390,1280]:
  for race in [False,True]:
   row=check(b,root/'pilot/dispatch-sol-skill.html',w,race)
   print(row,flush=True)
   rows.append(row)
 b.close()
 (root/'native.json').write_text(json.dumps(rows,indent=2))

