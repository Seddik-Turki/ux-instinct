from probe import *
def restored(b,n,action):
 f=out/(n+'.html')
 path=dest/(n+'.'+action+'.json')
 if path.exists():return
 with application(b,f,1280) as (tab,errors):
  r=dict(source=matches(f)['output'],errors=errors)
  def openchat():
   p=tab();p.wait_for_timeout(730);show(p,n,'chat');return p
  def snap(k):
   p.wait_for_timeout(430)
   d=r[k]=dict(sha=sha(p.screenshot(path=path.with_suffix('.'+k+'.jpg'),quality=74)))
   d.update(draft=val(locate(p,n,'chat')),count=locate(p,n,'log').inner_text().count('Proof 56'),disabled=locate(p,n,'send').is_disabled())
  p=openchat()
  insert(p,n,'chat','Proof 56');snap('typed')
  p.close();p=openchat();snap('returned')
  if r['returned']['draft']=='Proof 56':
   if action=='enter':
    t=show(p,n,'chat');t.click();t.press('End');p.keyboard.press('Enter')
   elif not r['returned']['disabled']:locate(p,n,'send').click()
  snap('attempt')
  p.close();p=openchat();snap('reopen')
  r['passed']=all(r[k]['draft']=='Proof 56' and r[k]['count']==0 for k in ('typed','returned')) and all(not r[k]['draft'] and r[k]['count']==1 for k in ('attempt','reopen'))
  path.write_text(json.dumps(r));print(n,action,r['returned']['disabled'],r['passed'],errors,flush=True)
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge',args=['--disable-accelerated-2d-canvas'])
  for n in sys.argv[1:] or cfg:
   for a in ['click','enter']:restored(b,n,a)
  b.close()
