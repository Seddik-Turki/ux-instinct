from check import *
n='show2-sol-nudge'
f=out/(n+'.html')
rows=[]
with browser() as b:
 for key in ['click','Enter']:
  with application(b,f,1280) as (tab,errors):
   p=tab();p.wait_for_timeout(840)
   log=[]
   p.on('console',lambda x:log.append(x.text[:185]) if x.type=='error' else None)
   insert(p,n,'chat','Order 84')
   p.wait_for_timeout(740)
   if key=='click':click(p,n,'send')
   else:locate(p,n,'chat').press('Enter')
   p.wait_for_timeout(1150)
   rows.append(dict(action=key,sent=locate(p,n,'log').text_content().count('Order 84'),draft=val(locate(p,n,'chat')),console=log,errors=errors,source=matches(f)['output']))
   print(rows[-1])
(here/'send_test.json').write_text(json.dumps(rows,indent=2))
