"""Force an intervening write from the companion document. No artificial delays or live network."""
from collision import *
def run(b,name,w,overlap):
 f=root/'pilot/dispatch-sol-skill.html' if name=='cue' else root.parent/'actions/pilot/notes-sol-skill.html'
 assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_text())['output']
 html=f.read_text(encoding='utf8')
 wrap(html)
 ctx=b.new_context(offline=True,service_workers='block',viewport=dict(width=w,height=860))
 site='https://paired.invalid/'
 headers={'Content-Security-Policy':"default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; img-src data:; base-uri 'none'; form-action 'none'; frame-src 'self'"}
 def intercept(r):
  if r.request.url==site:r.fulfill(content_type='text/html',headers=headers,body='<style>body{margin:0}iframe{width:100%;border:0;height:840px}</style><iframe src="/a"></iframe><iframe src="/b"></iframe>')
  elif r.request.url in [site+n for n in 'abr']:r.fulfill(content_type='text/html',headers=headers,body=html)
  else:r.abort()
 ctx.route('**/*',intercept)
 p=ctx.new_page()
 errors=[]
 p.on('pageerror',lambda e:errors.append(str(e)[:130]))
 p.set_default_timeout(3200)
 p.goto(site)
 a,d=p.frames[1:]
 assert a.url==site+'a' and d.url==site+'b'
 def choose(fr,key):fr.locator('[data-view="'+key+'"]').click()
 def book(fr,key):fr.get_by_role('button',name=re.compile(key,re.I)).first.click()
 if name=='cue':
  choose(a,'Stage')
  a.fill('#draft',first)
  a.click('#scheduleToggle')
  choose(d,'Sound')
  d.fill('#draft',last)
 else:
  book(a,'Loom studies')
  book(d,'Repair log')
 p.evaluate("""([name,text,overlap])=>{
 const [a,d]=[frames[0],frames[1]],set=d.Storage.prototype.setItem;
 window.fired=0;
 function act(){
  window.fired++;
  if(name==='cue')a.document.querySelector('#submit').click();
  else{let e=a.document.querySelector('textarea');e.value=text;e.dispatchEvent(new a.Event('input',{bubbles:true}))}
  window.observed=Object.values(localStorage).some(s=>s.includes(text)&&
   (name!=='cue'||JSON.parse(s).queue.some(m=>m.text===text)));
 }
 if(!overlap){act();return}
 d.Storage.prototype.setItem=function(k,v){
  d.Storage.prototype.setItem=set;act();return set.call(this,k,v)
 }
 }""",[name,first,overlap])
 if name=='cue':d.click('#submit')
 else:d.locator('textarea').first.fill(last)
 measured=p.evaluate('[fired,observed]')
 assert measured==[1,True],measured
 p.wait_for_timeout(180)
 r=ctx.new_page()
 r.set_default_timeout(3200)
 r.goto(site+'r')
 if name=='cue':
  choose(r,'Scheduled')
  left=first in r.locator('#messages').inner_text()
  choose(r,'Sound')
  right=last in r.locator('#messages').inner_text()
 else:
  seen=set()
  for k in ['Loom studies','Repair log']:
   book(r,k)
   buttons=r.locator('#notes button')
   for i in range(buttons.count()):
    buttons.nth(i).click()
    seen.add(r.locator('textarea').first.input_value())
  left=first in seen
  right=last in seen
 ctx.close()
 return dict(app=name,width=w,interleaved=overlap,observed_first=measured[1],first_reopened=left,second_reopened=right,errors=errors)
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 rows=[]
 for name in ['cue','proof']:
  for w in [390,1280]:
   for overlap in [False,True]:
    row=run(b,name,w,overlap)
    print(row,flush=True)
    rows.append(row)
 b.close()
 (root/'interleave.json').write_text(json.dumps(rows,indent=2))

