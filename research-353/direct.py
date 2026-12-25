import sys
from pathlib import Path
sys.path.insert(0,str(Path('../research-350').resolve()))
from workflow import *
n='show1-sol-nudge'
f=out/(n+'.html')
md=matches(f)
s=get(f)
button=cfg[n]['sendButton']
before='form.addEventListener("submit",event => {'
after='form.querySelector("button")?.addEventListener("click",event => {'
assert s.count(before)==1
assert s.count('<button type="submit" disabled>Send</button>')==1
changed=s.replace(before,after).replace('<button type="submit" disabled>Send</button>','<button type="button" disabled>Send</button>')
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for tag,html in [('original',s),('direct',changed)]:
  target=Path(tag+'.html').resolve()
  target.write_bytes(html.encode())
  r=dict(source=md['output'],output=sha(target.read_bytes()),diagnostic=True)
  trace=target.with_suffix('.json')
  trace.write_text(json.dumps(r))
  for route in ['click','enter']:
   with application(b,target,1280) as (tab,errors):
    p=tab();p.wait_for_timeout(720)
    warnings=[]
    p.on('console',lambda m:warnings.append(m.text[:140]) if 'sandbox' in m.text.lower() else None)
    t=field(p,n,'chat')
    write(p,t,'Larch 783')
    assert locator(p,button).is_enabled()
    if route=='click':locator(p,button).click()
    else:t.press('Enter')
    p.wait_for_timeout(880)
    r[route]=dict(sent=loc(p,n,'log').inner_text().count('Larch 783')==1 and value(field(p,n,'chat'))=='',warnings=warnings,errors=errors)
    print(tag,route,r[route],flush=True)
    assert not errors
  trace.write_text(json.dumps(r,indent=2))
 b.close()
