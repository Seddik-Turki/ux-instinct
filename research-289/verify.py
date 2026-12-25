from pathlib import Path
import sys
lab=Path.cwd()
sys.path.insert(0,str(lab.parent/'research-280'))
from workflow import *
configs={n:read(lab.parent/f'research-{n}/selectors.json') for n in [278,280]}
width=int(sys.argv[1])
checks=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 p=b.new_page(viewport=dict(width=width,height=860))
 p.set_default_timeout(7600)
 errors=[]
 p.on('pageerror',lambda e:errors.append(str(e)[:125]))
 assert p.goto('http://127.0.0.1:48731/289/Review').ok
 for i in range(4):
  p.select_option('#trial',str(i))
  side=p.evaluate('sides[index]')
  name='show'+str(1+i//2)+'-'+('astra' if i%2==0 else 'sol')+'-nudge'
  p.click('#openLab')
  assert p.locator('#draftLab').evaluate('e=>e.scrollWidth<=e.clientWidth+1')
  for k in ['chat','note']:
   p.select_option('#labKind',k)
   for j in [0,1]:
    n=280 if side==j else 278
    cfg[name]=configs[n][name]
    p.focus('#labA')
    p.keyboard.press('ArrowRight' if j else 'ArrowLeft')
    frame=p.locator('#run-'+k+'-'+str(j))
    assert frame.is_visible()
    z=frame.element_handle().content_frame()
    p.wait_for_timeout(690)
    act(z,name,'home')
    t=field(z,name,k)
    s=value(t)
    assert s.startswith('Birch 416 '),(n,name,k,s[:11],errors)
    if n==280:
     parent=cfg[name][k].split('|')[0]
     def q(sel):return locator(z,parent+'|'+sel)
     select=q('select:visible')
     if select.count():
      option=select.locator('option').filter(has_text='Hazel 527').first
      select.select_option(value=option.get_attribute('value'))
      if q('#keep:visible').count():q('#keep:visible').click()
     elif name=='show1-sol-nudge':
      q('#choices button:has-text("Hazel 527")').click()
     elif name=='show2-sol-nudge':
      q('p.version:has-text("Hazel 527")').locator('xpath=following-sibling::button[1]').click()
     else:
      assert k=='note' and name=='show2-astra-nudge'
      checks.append([name,n,k,'no choice'])
      continue
     p.wait_for_timeout(560)
     assert value(field(z,name,k)).startswith('Hazel 527 '),(name,k,errors)
     if k=='chat':
      act(z,name,'send')
      p.wait_for_timeout(800)
      assert loc(z,name,'log').inner_text().count('Hazel 527')==1,(name,k,errors)
     else:save(z,name)
    checks.append([name,n,k,'ok'])
  p.click('#labReset')
  p.click('#labClose')
  p.wait_for_timeout(180)
  assert not p.locator('#labFrames iframe').count() and not errors,errors
  assert not p.locator('#result').inner_text().strip()
  print(width,i,len(checks),flush=True)
 b.close()
assert len(checks)==16
Path('lab'+str(width)+'.json').write_text(json.dumps(checks))
