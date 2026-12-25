from navigation import *
from layout import Instrument
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in sorted(out.glob('*.html')):
  matches(f)
  with application(Instrument(b),f,600) as (tab,errors):
   p=setup(tab)
   p.locator('button,[role=button]').filter(has_text=re.compile('top',re.I)).first.click()
   p.wait_for_timeout(800)
   name_button(p).click()
   a=coordinates(p)
   for i,k in [(0,'ArrowLeft'),(1,'ArrowDown')]:
    before=coordinates(p)
    after=key(p,k)
    step=after[1][i]-before[1][i]
    if not step:break
    for j in range(min(60,round((a[0][i]-after[1][i])/step))):p.keyboard.press(k)
   p.evaluate('scrollTo(0,0)')
   p.wait_for_timeout(480)
   end=coordinates(p)
   r=p.evaluate(get(root/'bounds.js'))
   r.update(start=a,end=end,errors=errors)
   f.with_suffix('.cluster').write_text(json.dumps(r))
   p.screenshot(path=f.with_suffix('.cluster.jpg'),quality=92,full_page=True)
   print(f.stem,end[:2],r['warnings'],r['cut'],flush=True)
 b.close()
