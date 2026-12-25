from probe import *
older=root.parent/'research-408'
stages=['send','draft','return','online','final']
def trial(b,f):
 n=f.stem
 group='earlier' if f.parent.parent==older else 'checks'
 path=root/group/(n+'.restart.json')
 if path.exists():return
 cfg[n]=read(f.parent.parent/'selectors.json')[n]
 r=dict(source=matches(f)['output'],app=n,mode='restart')
 with application(b,f,1280) as (tab,errors):
  r['errors']=errors
  def snap(k):
   t=show(p,n,'chat');p.wait_for_timeout(540)
   log=locate(p,n,'log').inner_text()
   r[k]=dict(online=p.evaluate('navigator.onLine'),first=log.count('Reed 36'),second=log.count('Clay 52'),draft=val(t),tail=log[-140:],sha=sha(p.screenshot(path=path.with_suffix('.'+k+'.jpg'),quality=76)))
  try:
   p=tab();p.wait_for_timeout(650)
   if cfg[n].get('noChat'):
    r.update(unavailable=True,continued=False)
    for key in stages:
     if key in ('return','final'):p.close();p=tab();p.wait_for_timeout(640)
     if key=='online':p.context.set_offline(False)
     assert not show(p,n,'chat').is_visible()
     snap(key)
    path.write_text(json.dumps(r));print('Verified hidden composer');return
   t=show(p,n,'chat');t.click();p.keyboard.type('Reed 36',delay=32);click(p,n,'send');snap('send')
   t=show(p,n,'chat');t.click();t.press('End');p.keyboard.type('Clay 52',delay=32);snap('draft')
   p.close(run_before_unload=False);p=tab();p.wait_for_timeout(620);snap('return')
   p.context.set_offline(False);p.wait_for_timeout(1200);snap('online')
   r['continued']=bool(r['online']['draft'].strip())
   if r['continued']:click(p,n,'send')
   p.close();p=tab();p.wait_for_timeout(680);snap('final')
   assert [r[k]['online'] for k in stages]==[False]*3+[True]*2
  except Exception as e:r['issue']=str(e)[:250]
 path.with_suffix('.issue' if 'issue' in r else '.json').write_text(json.dumps(r))
 print(group,n,r.get('issue') or [[r[k]['draft'],r[k]['first'],r[k]['second']] for k in stages],flush=True)
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for base in [root]:
   for f in sorted((base/'outputs').glob('*.html')):
    if base==older and f.stem.endswith('control'):continue
    if not f.with_suffix('.json').exists() or f.stem not in read(base/'selectors.json'):continue
    if len(sys.argv)==1 or f.stem in sys.argv[1:]:trial(b,f)

