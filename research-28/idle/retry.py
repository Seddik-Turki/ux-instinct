"""Use two browser tabs and an intercepted test origin. Never contact a server."""
from pathlib import Path
import sys,json,hashlib,re
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent/'actions'))
from gallery import wrap
first='Tangerine swatch 817'
last='Celadon swatch 914'
def test(b,f,w,same,seed,delay):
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
 def choose(p,book):p.get_by_role('button',name=re.compile(book,re.I)).first.click()
 def body(p):return p.locator('textarea').first
 a=tab()
 choose(a,'Loom studies')
 if seed:
  body(a).fill('Starting point')
  a.wait_for_timeout(350)
 d=tab()
 book='Loom studies' if same else 'Repair log'
 choose(d,book)
 if delay:
  d.evaluate("""()=>{const save=Storage.prototype.setItem;window.resume=()=>Storage.prototype.setItem=save;Storage.prototype.setItem=()=>{throw new DOMException("Test only","QuotaExceededError")}}""")
  body(d).fill('Pending swatch')
  d.wait_for_timeout(350)
 body(a).fill(first)
 a.wait_for_timeout(300)
 if delay:d.evaluate("()=>{window.resume()}")
 body(d).fill(last)
 d.wait_for_timeout(420)
 status=d.locator('#status').first.text_content()
 before=body(d).input_value()
 r=tab()
 seen=set()
 for name in ['Loom studies','Repair log']:
  choose(r,name)
  items=r.locator('#notes button')
  seen.add(body(r).input_value())
  for i in range(items.count()):
   items.nth(i).click()
   seen.add(body(r).input_value())
 row=dict(width=w,same=same,seed=seed,failed_first_write=delay,first_in_list=first in seen,second_in_list=last in seen,second_still_open=last==before,status=status,errors=errors)
 ctx.close()
 return row
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  results={}
  for arm in ['skill']:
   f=root/'pilot'/('notes-sol-'+arm+'.html')
   rows=results[arm]=[]
   for w in [1280,390]:
    for same in [False,True]:
     for seed,delay in [(False,False),(True,False),(True,True)]:
      row=test(b,f,w,same,seed,delay)
      rows.append(row)
      print(arm,w,same,seed,delay,row['first_in_list'],row['second_in_list'],row['second_still_open'],flush=True)
   (root/'collision.json').write_text(json.dumps(results,indent=2))
  b.close()

