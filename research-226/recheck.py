from transfer import *
exec(get(root/'panelcheck.py').split('with sync_playwright()')[0])
name='show2-sol-nudge'
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for mode in ['check','return']:
  target=root/(mode+'Review.json')
  rows=read(target.with_suffix('.initial'))
  assert len(rows)==16
  sys.argv=['recheck.py','Review']+(['visit'] if mode=='return' else [])
  for w in (1280,390):
   p=b.new_page(viewport=dict(width=w,height=860))
   p.set_default_timeout(8500)
   assert p.goto('http://127.0.0.1:48731/226/Review').ok
   p.select_option('#trial','3')
   p.click('summary')
   j=p.evaluate('sides[index]')
   p.click('#solo'+'AB'[j])
   p.wait_for_timeout(750)
   r=exercise(p,j,w)
   print(mode,r,flush=True)
   assert r['name']==name
   old=next(row for row in rows if row['width']==w and row['name']==name)
   rows[rows.index(old)]=r
   p.close()
  target.write_text(json.dumps(rows))
 b.close()
