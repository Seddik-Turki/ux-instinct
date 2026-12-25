from pathlib import Path
import sys
sys.path.insert(0,str(Path('../research-310').resolve()))
from test import *
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 review=b.new_page(viewport=dict(width=1280,height=860))
 review.set_default_timeout(6500)
 assert review.goto('http://127.0.0.1:48731/320/Review').ok
 for i in range(4):
  review.select_option('#trial',str(i))
  key=review.evaluate("records[index].id.split('-').slice(-2).join('-')")
  side=review.evaluate('sides[index]')
  for j,label in enumerate('AB'):
   n=key+('-nudge' if j==side else '-control')
   dest=Path(n+'.tab.json')
   if dest.exists():continue
   review.click('#solo'+label)
   main=review.locator('#panels iframe').nth(j).element_handle().content_frame()
   main.locator('canvas:visible').first.wait_for()
   review.wait_for_timeout(640)
   r=dict(name=n,original=coords(main,n),errors=[])
   with review.context.expect_page() as event:review.get_by_role('button',name='Open '+label+' in a new tab').click()
   p=event.value
   p.on('pageerror',lambda e:r['errors'].append(str(e)[:140]))
   p.set_default_timeout(6300)
   try:
    p.locator('iframe').wait_for()
    assert p.evaluate('window.opener===null && document.body.children.length===1')
    f=p.locator('iframe').element_handle().content_frame()
    f.locator('canvas:visible').first.wait_for()
    f.evaluate('window.qaSame=98')
    prev=r['original']
    for w in [1280,390,1280]:
     p.set_viewport_size(dict(width=w,height=860))
     p.wait_for_timeout(670)
     assert f.evaluate('window.qaSame===98 && innerWidth')==w
     d=dict(width=w,before=coords(f,n))
     r.setdefault('steps',[]).append(d)
     patch=d['point']=locate(f)
     assert patch and patch[2]>=40,patch
     p.mouse.click(*patch[:2])
     d['picked']=coords(f,n)
     p.keyboard.press('ArrowRight')
     d['after']=coords(f,n)
     d['ok']=prev==d['before']==d['picked'] and change(d['picked'],d['after'],1)
     prev=d['after']
    r['separate']=coords(main,n)==r['original']
    r['ok']=r['separate'] and all(d['ok'] for d in r['steps']) and not r['errors']
   except Exception as e:r['issue']=repr(e)[:150]
   p.close()
   dest.write_text(json.dumps(r))
   print(n,r.get('ok'),r.get('issue'),flush=True)
 b.close()
