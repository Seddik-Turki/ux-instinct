from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='chrome')
 p=b.new_page(viewport=dict(width=1280,height=1200))
 errors=[];p.on('pageerror',lambda e:errors.append(str(e)[:130]))
 p.goto(Path('Try.html').resolve().as_uri())
 for k in p.evaluate('Object.keys(builds)'):
  app=k.split('|')[0]
  p.evaluate("""k=>{let [a,m,h,r]=k.split('|');app=a;$('model').value=m;$('host').value=h;$('rep').value=r;render()}""",k)
  p.wait_for_timeout(460)
  for i,f in enumerate(p.frames[1:]):
   uid=p.evaluate('i=>builds[key()][i].id',i)
   flags={'signup':"password.value==='changed9'&&password2.value==='example8'",'rank':"document.querySelector('.person-name').textContent==='Jeff Bezos'",'player':"video.currentTime===11&&video.readyState>=2",'ledger':"document.querySelector('#balance').innerText==='$170.00'"}
   if not f.evaluate(flags[app]):print('check',uid,flush=True)
   if app=='signup' and f.evaluate("password2.getAttribute('aria-invalid')!=='true'"):print('not flagged',uid,flush=True)
 print('48 pairs, errors',errors[:5])
 b.close()
