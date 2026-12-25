import sys,json
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 passed=[]
 for key in (sys.argv[1:] or ['305','303','311','307']):
  for w in [1280,390]:
   p=b.new_page(viewport={'width':w,'height':830},screen={'width':1440,'height':900})
   p.set_default_timeout(6200)
   errors=[]
   p.on('pageerror',lambda e:errors.append(str(e)[:130]))
   assert p.goto('http://127.0.0.1:48731/'+key+'/Review').ok
   p.wait_for_timeout(600)
   assert p.locator('.goFull').count()==2,errors
   if key=='307':p.select_option('#size',label='568 × 320')
   p.click('#both')
   p.click('#design button:first-child')
   assert p.evaluate("ballots[index].design==='A'")
   for j,side in enumerate('AB'):
    fr=p.locator('#panels iframe').nth(j)
    z=fr.element_handle().content_frame()
    assert z.evaluate("document.body.innerText.trim().length>10")
    before=z.evaluate("[innerWidth,innerHeight]")
    draft=z.locator('input:not([type]):visible,input[type=text]:visible,textarea:visible').first
    editing=draft.count() and draft.is_editable()
    if editing:draft.fill('Keep this')
    z.evaluate('window.qaSentinel=123')
    full=p.get_by_role('button',name='Full screen '+side,exact=True)
    full.click()
    p.wait_for_function("document.fullscreenElement!==null")
    p.wait_for_timeout(350)
    assert fr.evaluate("e=>e===document.fullscreenElement")
    assert z.evaluate("window.qaSentinel===123")
    assert p.evaluate("()=>{let r=document.fullscreenElement.getBoundingClientRect();return r.x===0&&r.y===0&&r.width===innerWidth&&r.height===innerHeight}"),fr.bounding_box()
    assert z.evaluate('[innerWidth,innerHeight]')==p.evaluate('[innerWidth,innerHeight]')
    if not j and key=='305':p.screenshot(path='fullscreen-'+str(w)+'.jpg',quality=83)
    p.evaluate("document.exitFullscreen()")
    p.wait_for_timeout(350)
    assert z.evaluate("[innerWidth,innerHeight]")==before
    assert z.evaluate("window.qaSentinel===123")
    if editing:assert draft.input_value()=='Keep this'
    assert full.evaluate("e=>document.activeElement===e")
    with p.context.expect_page() as event:p.get_by_role('button',name='Open '+side+' in a new tab').click()
    new=event.value
    new.wait_for_load_state()
    new.wait_for_timeout(570)
    assert new.evaluate('window.opener===null && document.body.children.length===1')
    a=new.locator('iframe')
    assert a.get_attribute('sandbox')==fr.get_attribute('sandbox')
    assert a.get_attribute('srcdoc')==fr.get_attribute('srcdoc')
    assert a.element_handle().content_frame().evaluate('document.body.innerText.trim().length>10')
    new.reload()
    new.wait_for_timeout(430)
    assert new.locator('iframe').get_attribute('srcdoc')==fr.get_attribute('srcdoc')
    new.close()
    assert p.evaluate("ballots[index].design==='A'")
    assert p.locator('#submitVote').is_enabled()
    assert set(errors)<=set(json.loads(Path("failures.json").read_text()).values()),errors
    passed.append([key,w,side])
    print(passed[-1],flush=True)
   if p.locator('#trial option').count()>1:
    p.select_option('#trial','1')
    p.wait_for_timeout(400)
    assert p.locator('.goFull').count()==2
   assert p.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
   p.close()
 b.close()
 Path('fullscreen-check-'+sys.argv[1]+'.json' if sys.argv[1:] else 'fullscreen-check.json').write_text(json.dumps(passed))


