from probe import *
seq=['first','press','second','online','again','reload']
def test(b,n,m):
 path=dest/(n+'.'+m+'.json')
 if path.exists():return
 f=out/(n+'.html')
 r=dict(app=n,source=matches(f)['output'],mode=m)
 with application(b,f,1280) as (tab,errors):
  r['errors']=errors
  def snap(k):
   t=show(p,n,'chat');p.wait_for_timeout(412)
   log=locate(p,n,'log').inner_text()
   r[k]=dict(online=p.evaluate('navigator.onLine'),first=log.count('Brick 42'),second=log.count('Slate 77'),draft=val(t),tail=log[-120:],sha=sha(p.screenshot(path=path.with_suffix('.'+k+'.jpg'),quality=73)))
  try:
   p=tab()
   if m=='connected':p.context.set_offline(False)
   p.wait_for_timeout(610);t=show(p,n,'chat');t.click();p.keyboard.type('Brick 42',delay=36)
   snap('first');click(p,n,'send');snap('press')
   t=show(p,n,'chat');t.click();t.press('End');p.keyboard.type('Slate 77',delay=36);snap('second')
   if m=='queued':p.context.set_offline(False)
   p.wait_for_timeout(880);snap('online');click(p,n,'send');snap('again')
   p.close();p=tab();p.wait_for_timeout(840);snap('reload')
  except Exception as e:r['issue']=str(e)[:330]
 path.with_suffix('.issue' if 'issue' in r else '.json').write_text(json.dumps(r))
 print(n,m,r.get('issue') or [r['press']['draft'],r['second']['draft'],r['reload']['first'],r['reload']['second']],errors,flush=True)
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for n in reversed(cfg):
   for m in ['queued','connected']:test(b,n,m)
