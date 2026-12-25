from exercise import *
name='show2-sol-nudge'
f=out/(name+'.html')
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 with application(b,f,1280) as (tab,errors):
  p=tab()
  p.wait_for_timeout(720)
  interact(p,'toggle',name)
  t=fields(p,name)[1]
  write(p,t,draft)
  t.evaluate("""e=>{window.trace=[];addEventListener('message',ev=>trace.push({urlOrigin:location.origin,globalOrigin:self.origin,incoming:ev.origin,source:ev.source===parent,action:ev.data.action}))}""")
  interact(p,'send',name)
  p.wait_for_timeout(900)
  r=dict(trace=t.evaluate('e=>trace'),click=t.input_value(),count=getloc(p,'log',name).inner_text().count(draft))
  t.press('Enter')
  p.wait_for_timeout(920)
  r.update(enter=t.input_value(),after=getloc(p,'log',name).inner_text().count(draft),errors=errors)
  print(r)
  Path('origin.json').write_text(json.dumps(r))
 b.close()
