from interact import *
name='sunyard'
rows=[]
with browser() as b:
 for method in ['click','Enter']:
  with application(b,base/name/'transition.html',1280) as (tab,errors):
   p=tab();p.wait_for_timeout(950)
   doc,t,btn,log=controls(p,name)
   t.click();p.keyboard.insert_text('Probe 28');p.wait_for_timeout(590)
   if method=='click':btn.click()
   else:t.press('Enter')
   def point(label):
    rows.append(dict(method=method,step=label,text=val(t),copies=log.text_content().count('Probe 28'),enabled=btn.is_enabled()))
   for ms in [200,800,2200]:
    p.wait_for_timeout(ms);point('+'+str(ms))
   t.click();t.press('End');p.keyboard.insert_text('Next 91');p.wait_for_timeout(550);point('new typing')
   p.close();p=tab();p.wait_for_timeout(900);doc,t,btn,log=controls(p,name);point('reopen')
   assert not errors
(base/'transition_test.json').write_text(json.dumps(rows,indent=2))
print(rows)
