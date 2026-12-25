from workflow import *
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for name in ['show1-astra-control','show2-astra-control']:
  f=out/(name+'.html')
  for mode in ['switch','unchanged']:
   if mode=='unchanged' and name.startswith('show1'):continue
   dest=f.with_suffix('.'+mode)
   if dest.exists():continue
   with application(b,f,1280) as (tab,errs):
    def start():
     p=tab()
     p.set_default_timeout(6100)
     p.wait_for_timeout(970)
     interact(p,'home',name)
     return p
    p=start()
    def value():return draft_value(p,name)
    write(p,fields(p,name)[1],draft)
    assert value()==draft
    r=dict(source=matches(f)['output'],errors=errs)
    if mode=='unchanged':
     p.click('#editRecipe')
     p.wait_for_timeout(450)
     p.get_by_role('button',name='Save recipe').click()
     p.wait_for_timeout(450)
    r['after']=value()
    interact(p,'other',name)
    r['away']=value()
    interact(p,'home',name)
    r['back']=value()
    p.close()
    p=start()
    r['open']=value()
    dest.write_text(json.dumps(r))
    print(name,mode,r,flush=True)
 b.close()
