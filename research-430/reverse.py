from make import *
from check import browser,application,show,ready,insert,click,readall,angles,gesture,grips,locate
f=here/'cases/split.html'
with browser() as b,application(b,f,1280) as (tab,errors):
 r={}
 def front(p):
  p.bring_to_front();p.wait_for_timeout(790)
 def snap(p,key):
  show(p,name,'label');p.wait_for_timeout(620)
  r[key]=[readall(p,name)[:2],angles(p,name)]
  p.screenshot(path='shots/reverse.'+key+'.jpg',quality=75)
 a=tab();front(a);c=tab();front(c);front(a)
 insert(a,name,'essay','Notes 83. ');snap(a,'notes')
 front(c);insert(c,name,'label','Story 72. ');snap(c,'story')
 front(a);show(a,name,'chat');ready(a);gesture(a,grips[name]['left']);a.wait_for_timeout(630)
 front(c);insert(c,name,'chat','Order 85');click(c,name,'send');c.wait_for_timeout(640)
 front(a);snap(a,'return');c.close();a.close()
 q=tab();front(q);snap(q,'reopen')
 show(q,name,'chat');q.wait_for_timeout(510)
 r['sent']=locate(q,name,'log').text_content().count('Order 85')
 click(q,name,'versions');click(q,name,'save')
 insert(q,name,'essay','Later 94. ');snap(q,'later')
 click(q,name,'restore');snap(q,'restored')
 q.close();p=tab();front(p);snap(p,'after')
 Path('reverse.json').write_text(json.dumps(r))
 print(r['sent'],[(k,v[0][0][:10],v[0][1][:10],v[1]) for k,v in r.items() if k!='sent'],errors)
 assert not errors and r['sent']==1 and r['return']==r['reopen']==r['restored']==r['after'] and r['later']!=r['after']
 assert r['after'][1][0]!=76 and all(s in t for s,t in zip(['Story 72','Notes 83'],r['after'][0]))
