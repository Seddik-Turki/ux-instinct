from results import *
base=root/'bindings';base.mkdir(exist_ok=True)
def runbook(n):
 f=out/(n+'.html');dest=base/(n+'.json')
 if dest.exists():return
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  with application(b,f,1280) as (tab,errors):
   r=dict(source=matches(f)['output'],errors=errors)
   p=tab();p.wait_for_timeout(1150);p.set_default_timeout(5500)
   try:
    for key in ['home','other','winter','back']:
     if key=='winter' and key not in cfg[n]:
      t=loc(p,n,'home')
      if t.evaluate("e=>e.tagName")=='SELECT':t.select_option(index=2)
      else:p.get_by_text('Winter Almanac',exact=False).filter(visible=True).first.click()
     elif key!='home':act(p,n,'home' if key=='back' else key)
     p.wait_for_timeout(800)
     t=loc(p,n,'surface')
     t.evaluate("e=>e.scrollIntoView({block:'center'})")
     p.wait_for_timeout(400)
     r[key]=dict(angle=value(loc(p,n,'angle')),rect=t.bounding_box(),sha=sha(p.screenshot(path=base/(n+'.'+key+'.jpg'),quality=85)),surface=sha(t.screenshot()))
   except Exception as e:r['issue']=repr(e)[:210]
   dest.with_suffix('.issue' if 'issue' in r else '.json').write_text(json.dumps(r))
   print(n,r.get('issue'),[k for k in ['other','winter','back'] if k in r and r[k]['surface']==r['home']['surface']],errors,flush=True)
  b.close()
if __name__=='__main__':
 with ThreadPoolExecutor(2) as pool:list(pool.map(runbook,[n for n in cfg if not sys.argv[1:] or n in sys.argv[1:]]))


