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
 ctx.add_init_script("""window.used=new Set();const request=navigator.locks.request.bind(navigator.locks);navigator.locks.request=(key,...args)=>{used.add(key);return request(key,...args)}""")
 a=tab()
 choose(a,'Stage')
 post(a,'Warmup 019')
 a.wait_for_timeout(550)
 names=a.evaluate('Array.from(used)')
 if not names:
  ctx.close()
  return dict(locks=False,width=w)
 a.evaluate("""async names=>{window.unlock=[];await Promise.all(names.map(name=>new Promise(held=>{navigator.locks.request(name,()=>new Promise(resolve=>{unlock.push(resolve);held()}))}))) }""",names)
 post(a,first)
 a.wait_for_timeout(150)
 pending=a.evaluate('async()=> (await navigator.locks.query()).pending.length')
 if cancel:choose(a,'Sound')
 a.fill('#draft','')
 a.fill('#draft',first)
 a.evaluate('()=>{for(const release of unlock)release()}')
 a.wait_for_timeout(700)
 active=a.input_value('#draft')
 row=dict(width=w,switch_room=cancel,pending=pending,current_input_retained=active==first,errors=errors)
 r=tab()
 for room in ['Stage','Sound']:
  choose(r,room)
  r.wait_for_timeout(260)
  box=r.locator('#messages').inner_text()
  row[room]=dict(first=box.count(first),later=box.count(last),identical_text_in_composer=r.input_value('#draft')==first,draft=r.input_value('#draft')==last)
 ctx.close()
 return row
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 rows=[]
 for w in (390,1280):
  for change in [False,True]:
   row=check(b,root.parent/'labels/pilot/dispatch-sol-skill.html',w,change)
   print(row,flush=True)
   rows.append(row)
 b.close()
 (root/'previous-identical.json').write_text(json.dumps(rows,indent=2))


