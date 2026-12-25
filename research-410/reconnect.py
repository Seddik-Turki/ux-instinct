from probe import *
keys=['offline','queued','online','reload','again']
def runchat(b,n):
 f=out/(n+'.html');path=dest/(n+'.network.json')
 if path.exists():return
 r=dict(app=n,source=matches(f)['output'])
 with application(b,f,1280) as (tab,errors):
  r['errors']=errors
  def snap(k):
   show(p,n,'chat');p.wait_for_timeout(700)
   text=locate(p,n,'log').inner_text()
   r[k]=dict(online=p.evaluate('navigator.onLine'),copies=text.count('Gem 64'),draft=val(locate(p,n,'chat')),tail=text[-105:],sha=sha(p.screenshot(path=path.with_suffix('.'+k+'.jpg'),quality=76)))
  try:
   p=tab();p.wait_for_timeout(510)
   insert(p,n,'chat','Gem 64');snap('offline')
   click(p,n,'send');insert(p,n,'chat','Gem 65');snap('queued')
   p.context.set_offline(False);p.wait_for_timeout(950);snap('online')
   p.close();p=tab();p.wait_for_timeout(880);snap('reload')
   t=show(p,n,'chat');t.click();t.press('Control+a');p.keyboard.insert_text('Gem 64')
   p.wait_for_timeout(440);click(p,n,'send');snap('again')
   assert [r[k]['online'] for k in keys]==[False,False,True,True,True]
  except Exception as e:r['issue']=str(e)[:330]
 path.with_suffix('.issue' if 'issue' in r else '.json').write_text(json.dumps(r))
 print(n,r.get('issue') or [(r[k]['copies'],r[k]['draft']) for k in keys],errors,flush=True)
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for n in cfg:runchat(b,n)
