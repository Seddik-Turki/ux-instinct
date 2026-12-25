from transfer import *
exec(get(root/'panelcheck.py').split('with sync_playwright()')[0])
name='show1-astra-control'
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for mode in ['check','return']:
  target=root/(mode+'Review.json')
  initial=target.with_suffix('.initial')
  if not initial.exists():initial.write_bytes(target.read_bytes())
  previous=read(initial)
  assert len(previous)==16
  sys.argv=['recheck.py','Review']+(['visit'] if mode=='return' else [])
  p=b.new_page(viewport=dict(width=390,height=860))
  p.set_default_timeout(7500)
  assert p.goto('http://127.0.0.1:48731/212/Review').ok
  p.select_option('#trial','0')
  p.click('summary')
  j=p.evaluate('1-sides[index]')
  p.click('#solo'+'AB'[j])
  p.wait_for_timeout(700)
  r=exercise(p,j,390)
  print(mode,r,flush=True)
  assert r['name']==name and r.get('match')
  old=next(t for t in previous if t['width']==390 and t['name']==name)
  assert old.get('issue')
  previous[previous.index(old)]=r
  target.write_text(json.dumps(previous))
  p.close()
 b.close()
