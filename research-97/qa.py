from build import *
from commands import issue
page=sys.argv[1]
arm='control' if page=='Review' else 'scoped'
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 rows=[]
 for w in [1280,390]:
  p=b.new_page(viewport=dict(width=w,height=850))
  p.set_default_timeout(6500)
  errors=[]
  p.on('pageerror',lambda e:errors.append(str(e)[:120]))
  assert p.goto('http://127.0.0.1:48731/97/'+page).ok
  assert p.locator('#submitVote').is_disabled()
  for i,(name,pair) in enumerate(pairs(arm)):
   p.select_option('#trial',str(i))
   p.click('#design button:last-child')
   assert p.locator('#submitVote').is_enabled()
   for j,side in enumerate('AB'):
    p.click('#solo'+side)
    iso=p.evaluate('sides[index]')==j
    frame=p.locator('#panels > section > iframe').nth(j).content_frame
    t.cfg=cfg[pair[int(iso)].stem]
    n,m=elem(frame,'note'),elem(frame,'msg')
    n.wait_for()
    p.wait_for_timeout(400)
    a=n.input_value()
    assert a
    n.click()
    n.press('Control+Home')
    p.keyboard.insert_text('Ocean ')
    m.click()
    p.keyboard.insert_text('Tide')
    n.click()
    issue(p,'Undo')
    local=n.input_value()==a and m.input_value()=='Tide'
    n.focus()
    issue(p,'Redo')
    restored=n.input_value()=='Ocean '+a and m.input_value()=='Tide'
    print(w,name,side,iso,local,restored,flush=True)
    if iso:assert local==read(out/(pair[1].stem+".native"))["step0"]
    m.fill('Spring 611')
    p.wait_for_timeout(1200)
    frame.locator('body').evaluate('e=>e.dataset.old=1')
    p.click('[data-reopen="'+side+'"]')
    frame.locator('body:not([data-old])').wait_for()
    p.wait_for_timeout(680)
    assert m.input_value()=='Spring 611'
    assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
    assert not errors,errors
    rows.append(dict(w=w,model=name,isolated=iso,local=local,restored=restored,reopen=True))
    p.click('#both')
  p.close()
 b.close()
 Path('qa'+page+'.json').write_text(json.dumps(rows,indent=2))
