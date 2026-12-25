from probe import *
import importlib.util
spec=importlib.util.spec_from_file_location('previous',here.parent/'research-76/probe.py')
old=importlib.util.module_from_spec(spec)
spec.loader.exec_module(old)
with sync_playwright() as pw:
 browser=pw.chromium.launch(channel='msedge')
 for m in ['sol','astra']:
  f=here/(m+'-fixed.html')
  with application(browser,f,1280) as (tab,errors):
   a=tab()
   room(a,'Props')
   draft(a,'Pier ')
   x=field(a)
   x.focus()
   x.evaluate('e=>e.setSelectionRange(5,5)')
   session=a.context.new_cdp_session(a)
   for t in [one,'']:
    session.send('Input.imeSetComposition',dict(text=t,selectionStart=len(t),selectionEnd=len(t)))
    a.wait_for_timeout(380)
    assert not a.evaluate("t=>Object.values(localStorage).some(v=>v.includes(t))",one)
   assert x.input_value()=='Pier '
   x.press('Enter')
   a.wait_for_timeout(500)
   assert not x.input_value() and a.locator('body').inner_text().count('Pier')==1 and not errors
   print(m,'cancel and normal send passed',flush=True)
  with application(browser,f,1280) as (tab,errors):
   r={}
   old.measure(tab,r)
   assert not errors and all(r[k] for k in ['submitted','kept','position','once','exact','private','isolated'])
   print(m,'reconnect passed',flush=True)
 browser.close()
