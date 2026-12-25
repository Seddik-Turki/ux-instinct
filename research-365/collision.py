from workflow import *
n='show2-astra-control'
f=out/(n+'.html')
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 with application(b,f,1280) as (tab,errors):
  p=tab();p.wait_for_timeout(800)
  state=lambda:p.evaluate("""()=>['plan','send'].map(k=>[...document.querySelectorAll('#'+k)].map(e=>[e.localName,e.getAttribute('aria-pressed'),e.disabled]))""")
  r=dict(source=matches(f)['output'],before=state())
  loc(p,n,'top').click();p.wait_for_timeout(950)
  r['after']=state()
  write(p,field(p,n,'chat'),'Clay 515')
  r['typing']=state()
  p.keyboard.press('Enter')
  p.wait_for_timeout(750)
  r['sent']=loc(p,n,'log').inner_text().count('Clay 515')==1
  r['errors']=errors
  print(r)
  f.with_suffix('.conflict').write_text(json.dumps(r))
 b.close()
