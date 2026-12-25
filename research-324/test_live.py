from pathlib import Path
import sys
sys.path.insert(0,str(Path('../research-310').resolve()))
from test import *
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for w in [1280,390]:
  p=b.new_page(viewport=dict(width=w,height=860))
  p.set_default_timeout(6000)
  errors=[]
  p.on('pageerror',lambda e:errors.append(str(e)[:120]))
  assert p.goto('http://127.0.0.1:48731/320/Review').ok
  for i in range(4):
   p.select_option('#trial',str(i))
   key=p.evaluate("records[index].id.split('-').slice(-2).join('-')")
   side=p.evaluate('sides[index]')
   for j,label in enumerate('AB'):
    n=key+('-nudge' if j==side else '-control')
    dest=Path(n+'.'+str(w)+'.json')
    if dest.exists():continue
    p.click('#solo'+label)
    t=p.locator('#panels iframe').nth(j)
    f=t.element_handle().content_frame()
    f.locator('canvas:visible').first.wait_for()
    p.wait_for_timeout(760)
    r=dict(name=n,width=w,errors=errors)
    try:
     r['start']=coords(f,n)
     f.evaluate('window.qaSame=97')
     button=p.get_by_role('button',name='Full screen '+label,exact=True)
     for k in ['first','again']:
      button.click()
      p.wait_for_function('!!document.fullscreenElement')
      p.wait_for_timeout(650)
      assert t.evaluate('t=>t===document.fullscreenElement') and f.evaluate('window.qaSame===97')
      d=r[k]=dict(before=coords(f,n))
      patch=d['patch']=locate(f)
      assert patch and patch[2]>=40,patch
      p.mouse.click(*patch[:2])
      d['picked']=coords(f,n)
      p.keyboard.press('ArrowRight')
      d['moved']=coords(f,n)
      p.evaluate('document.exitFullscreen()')
      p.wait_for_timeout(590)
      assert f.evaluate('window.qaSame===97') and button.evaluate('e=>e===document.activeElement')
      d['returned']=coords(f,n)
      d['ok']=d['before']==d['picked'] and change(d['picked'],d['moved'],1) and d['returned']==d['moved']
     r['ok']=r['start']==r['first']['before'] and r['first']['returned']==r['again']['before'] and all(r[k]['ok'] for k in ['first','again']) and not errors
    except Exception as e:r['issue']=repr(e)[:190]
    if p.evaluate('!!document.fullscreenElement'):p.evaluate('document.exitFullscreen()')
    dest.write_text(json.dumps(r))
    print(n,w,r.get('ok'),r.get('issue'),flush=True)
  p.close()
 b.close()
