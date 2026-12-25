"""Use two browser tabs and an intercepted test origin. Never contact a server."""
from pathlib import Path
import sys,json,hashlib,re
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent/'actions'))
from gallery import wrap
first='Tangerine swatch 817'
last='Celadon swatch 914'
def test(b,f,w):
 raw=f.read_bytes()
 assert hashlib.sha256(raw).hexdigest()==json.loads(f.with_suffix('.json').read_text())['output']
 html=raw.decode()
 wrap(html)
 ctx=b.new_context(offline=True,viewport=dict(width=w,height=840),service_workers='block')
 url='https://proof.invalid/'
 ctx.route('**/*',lambda r:r.fulfill(body=html,content_type='text/html',headers={'Content-Security-Policy':"default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; img-src data:; base-uri 'none'; form-action 'none'"}) if r.request.url==url else r.abort())
 errors=[]
 def tab():
  p=ctx.new_page()
  p.set_default_timeout(2200)
  p.on('pageerror',lambda e:errors.append(str(e)[:90]))
  p.goto(url)
  return p
 a=tab()
 book=lambda p,key:p.get_by_role('button',name=re.compile(key,re.I)).first.click()
 book(a,'Loom studies')
 a.locator('textarea').first.fill('')
 a.locator('textarea').first.press_sequentially(first,delay=0)
 book(a,'Repair log')
 a.locator('textarea').first.fill('')
 a.locator('textarea').first.press_sequentially(last,delay=0)
 a.wait_for_timeout(1250)
 r=tab()
 results=dict(width=w,errors=errors)
 for name,goal in [('Loom studies',first),('Repair log',last)]:
  book(r,name)
  notes=r.locator('#notes button')
  count=0
  for i in range(notes.count()):
   notes.nth(i).click()
   count+=r.locator('textarea').first.input_value()==goal
  results[name]=dict(exact=count,entries=notes.count())
 ctx.close()
 return results
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 rows=[]
 for f in [root.parent/'actions/pilot/notes-sol-skill.html',root/'pilot/notes-sol-skill.html']:
  for w in [390,1280]:
   r=test(b,f,w)
   r['folder']=f.parents[1].name
   print(r,flush=True)
   rows.append(r)
 b.close()
 (root/'burst.json').write_text(json.dumps(rows,indent=2))

